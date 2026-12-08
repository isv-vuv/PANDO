"""Rebuild the QGIS inputs and exports required for the first Visum import."""
from __future__ import annotations

import json
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory

from core.app.app_core.centrality_edits import Change, EditSession, Table
from core.app.app_core.centrality_update import _generated_changes, refresh_assembly
from core.app.app_core.model_pipeline import MODEL_DESCRIPTIONS, ModelPipeline
from core.app.app_core.pipeline import UrbanActPipeline, post_process_exports_and_styles
from core.app.app_core.project import (
    load_pipeline_manifest,
    manifest_outputs_valid,
    save_pipeline_manifest,
    update_manifest_phase,
)


CENTRALITY_LAYERS = (
    'model2_ZoneClass/central_place_points.gpkg',
    'model2_ZoneClass/zone_adm2_typeno.gpkg',
    'model5_UrbanCentrality/zone_pa_ia1_ia2_points.gpkg',
    'model5_UrbanCentrality/zone_pa_ia1_ia2.gpkg',
)


class CentralityReview:
    def __init__(self, project_path):
        self.root = Path(project_path).resolve()
        self.session = EditSession(self.root, before_visum=True)

    def changed_models(self):
        state = self.session.state()
        current = self.session.revision('assembly', state)
        applied = state['products'].get('assembly', {}).get('inputs', {})
        return set(state['products'].get('review_rebuild', {}).get('inputs', {})) | {
            key for key in ('model2', 'model5')
            if key in current and current[key] != applied.get(key, state['sources'][key]['baseline'])
        }

    def needs_visum_import(self):
        state = self.session.state()
        assembled = state['products'].get('assembly', {}).get('inputs', {})
        imported = state['products'].get('visum_zones', {}).get('inputs', {})
        return assembled != imported

    @staticmethod
    def outputs(manifest, phase):
        saved = manifest.get('phases', {}).get(phase, {})
        if saved.get('status') != 'done' or not manifest_outputs_valid(saved):
            raise ValueError(f'Pipeline output missing or incomplete: {phase}')
        return dict(saved['outputs'])

    def _restore_zone_edits(self, path):
        table = Table.open(path)
        relative = path.relative_to(self.session.root).as_posix()
        changes = []
        rows = table.rows()
        for identity, values in self.session.state().get('overrides', {}).items():
            saved_path, name, key, value = json.loads(identity)
            if Path(saved_path).as_posix() != relative or name != table.name:
                continue
            matches = [row for row in rows if row.get(key) == value]
            if len(matches) != 1:
                raise ValueError(f'Edited zone {value} could not be identified in {path.name}')
            before = matches[0]
            after = dict(before)
            for field in ('TypeNo', 'XCoord', 'YCoord'):
                column = table.field(field)
                if column in values:
                    after[column] = values[column]
            if before != after:
                changes.append(Change(table, before, after))
        self.session.write_product_changes(changes)

    def model_finished(self, description, _raw_outputs, context):
        if description.key == 'model2':
            points = Table.open(context['central_place_points'])
            self.session.write_product_changes(_generated_changes(self.session, points, points))
            self._restore_zone_edits(Path(context['zone_adm2_typeno']).resolve())
        elif description.key == 'model5':
            self._restore_zone_edits(Path(context['zone_pa_ia1_ia2']).resolve())

    def preserve_reviewed_centres(self, log, stop_event):
        # Model 6 resolves competition between automatic centres. The manual
        # locations and membership take precedence in its final zone products.
        refresh_assembly(self.session, log, stop_event)

    def _rebuild_outer(self, manifest, callbacks, stop_event):
        phases = manifest['phases']
        nationwide_file = self.root / 'input/Nationwide_params.json'
        nationwide = json.loads(nationwide_file.read_text(encoding='utf-8')) if nationwide_file.is_file() else {}
        UrbanActPipeline(str(self.root), {}).run(
            model2_parameters=phases['model2'].get('parameters'),
            model3_parameters=phases['model3'].get('parameters'),
            model5_parameters=phases['model5'].get('parameters'),
            run_nationwide_intensity=nationwide.pop('enabled', False),
            nationwide_parameters=nationwide,
            callbacks=callbacks,
            stop_event=stop_event,
            centrality_review=self,
        )

    def _rebuild_inner(self, manifest, callbacks, stop_event):
        context = {'local_crs': manifest.get('local_crs')}
        for phase in ('osm_phase_a', 'model1', 'model2', 'model4', 'model5'):
            context.update(self.outputs(manifest, phase))
        description = next(item for item in MODEL_DESCRIPTIONS if item.key == 'model6')
        callbacks.phase_started(description.name, 1, 2)
        update_manifest_phase(manifest, 'model6', 'running')
        save_pipeline_manifest(str(self.root), manifest)
        try:
            result = ModelPipeline(
                str(self.root), model_directory=manifest.get('active_model_source'),
                descriptions=(description,),
            ).run(
                context, stop_event=stop_event, on_log=callbacks.log,
                on_progress=callbacks.phase_progress, on_progress_text=callbacks.phase_detail,
                on_file_locked=callbacks.file_locked,
            )
            self.preserve_reviewed_centres(callbacks.log, stop_event)
            callbacks.phase_started('Exporte und Projektaufbereitung', 2, 2)
            post_process_exports_and_styles(
                str(self.root), log=callbacks.log, require_zone_exports=True, refresh_model5_points=False,
            )
            update_manifest_phase(manifest, 'model6', 'done', outputs={
                output.context_key: result.context[output.context_key] for output in description.outputs
            })
        except Exception as exc:
            update_manifest_phase(manifest, 'model6', 'failed', error=str(exc))
            raise
        finally:
            save_pipeline_manifest(str(self.root), manifest)

    def run(self, *, callbacks, stop_event):
        changed = self.changed_models()
        if not changed:
            return
        revision = self.session.revision('assembly')
        manifest = load_pipeline_manifest(str(self.root))
        # A failed run can invalidate output files even if the user later undoes
        # every edit. Keep the required range until the exports succeed.
        self.session.complete('review_rebuild', {key: revision.get(key) for key in changed})
        if 'model2' in changed:
            # Keep editable inputs available for a retry if a model fails.
            with TemporaryDirectory(dir=self.root, prefix='centrality-review-') as backup:
                sources = [
                    self.root / 'processed/qgis_output' / path for path in CENTRALITY_LAYERS
                ]
                for source in sources:
                    shutil.copy2(source, Path(backup) / source.name)
                try:
                    self._rebuild_outer(manifest, callbacks, stop_event)
                except Exception:
                    for source in sources:
                        shutil.copy2(Path(backup) / source.name, source)
                    raise
        else:
            self._rebuild_inner(manifest, callbacks, stop_event)
        if stop_event.is_set():
            raise InterruptedError('Centrality recalculation stopped')
        rebuilt = ('model2', 'model5') if 'model2' in changed else ()
        self.session.complete('assembly', revision, rebuilt_sources=rebuilt, clear_product='review_rebuild')
        if rebuilt:
            # Recreated GeoPackages can assign new feature IDs.
            self.session.commands.clear()
            self.session.position = 0
