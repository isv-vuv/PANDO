import tempfile
import unittest
from pathlib import Path
from threading import Event
from unittest.mock import patch

from core.app.app_core.centrality_edits import Change, Command, Table, connect
from core.app.app_core.centrality_review import CENTRALITY_LAYERS, CentralityReview
from core.app.app_core.pipeline import PipelineCallbacks
from core.app.app_core.project import save_pipeline_manifest


class CentralityReviewTests(unittest.TestCase):
    def setUp(self):
        project = tempfile.TemporaryDirectory()
        self.addCleanup(project.cleanup)
        self.root = Path(project.name)
        save_pipeline_manifest(str(self.root), {})
        self.review = CentralityReview(self.root)
        self.paths = [self.root / 'processed/qgis_output' / path for path in CENTRALITY_LAYERS]
        for path in self.paths:
            path.parent.mkdir(parents=True, exist_ok=True)
            with connect(path) as db:
                db.executescript('''
                    CREATE TABLE gpkg_geometry_columns(table_name TEXT,column_name TEXT,srs_id INTEGER);
                    CREATE TABLE gpkg_contents(table_name TEXT,last_change TEXT);
                    CREATE TABLE features(fid INTEGER PRIMARY KEY, ZONENO INTEGER, TypeNo INTEGER, geom BLOB);
                    INSERT INTO gpkg_geometry_columns VALUES ('features','geom',3857);
                    INSERT INTO gpkg_contents VALUES ('features',NULL);
                    INSERT INTO features VALUES (1,10,2,NULL);
                ''')

    def edit(self, model, indexes):
        changes = []
        for index in indexes:
            table = Table.open(self.paths[index])
            before = table.rows()[0]
            changes.append(Change(table, before, {**before, 'TypeNo': 3}))
        self.review.session.execute(Command('level', model, 'level', changes))

    def test_selects_models_and_requires_full_import_until_acknowledged(self):
        with patch.object(self.review, '_rebuild_inner') as inner, patch.object(self.review, '_rebuild_outer') as outer:
            self.review.run(callbacks=PipelineCallbacks(), stop_event=Event())
            inner.assert_not_called()
            outer.assert_not_called()
            self.edit('model5', (2, 3))
            self.review.session.undo()
            self.assertEqual(self.review.changed_models(), set())
            self.review.session.redo()
            self.review.run(callbacks=PipelineCallbacks(), stop_event=Event())
            inner.assert_called_once()
            outer.assert_not_called()
            self.assertTrue(CentralityReview(self.root).needs_visum_import())
            self.edit('model2', (0, 1))
            self.review.run(callbacks=PipelineCallbacks(), stop_event=Event())
            inner.assert_called_once()
            outer.assert_called_once()
        reopened = CentralityReview(self.root)
        self.assertEqual(reopened.changed_models(), set())
        self.assertTrue(reopened.needs_visum_import())
        reopened.session.complete('visum_zones', reopened.session.revision('assembly'))
        self.assertFalse(CentralityReview(self.root).needs_visum_import())
        table = Table.open(self.paths[0])
        before = table.rows()[0]
        reopened.session.execute(Command('level', 'model2', 'level', [
            Change(table, before, {**before, 'TypeNo': 4}),
        ]))
        reopened.session.undo()
        self.assertEqual(reopened.changed_models(), set())

    def test_failed_outer_run_restores_inputs_and_stays_pending(self):
        self.edit('model2', (0, 1))
        self.edit('model5', (2, 3))

        def fail(*_):
            self.paths[0].write_bytes(b'incomplete output')
            raise RuntimeError('Model failed')

        with patch.object(self.review, '_rebuild_outer', side_effect=fail):
            with self.assertRaisesRegex(RuntimeError, 'Model failed'):
                self.review.run(callbacks=PipelineCallbacks(), stop_event=Event())
        self.assertEqual(Table.open(self.paths[0]).rows()[0]['TypeNo'], 3)
        self.assertEqual(CentralityReview(self.root).changed_models(), {'model2', 'model5'})
        self.review.session.undo()
        self.review.session.undo()
        self.assertEqual(CentralityReview(self.root).changed_models(), {'model2', 'model5'})
