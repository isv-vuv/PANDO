from pathlib import Path
from threading import Event

from core.app.app_core.centrality_review import CENTRALITY_LAYERS, CentralityReview
from core.app.app_core.pipeline import PipelineCallbacks
from core.app.app_core.result_maps import create_qgis_project_for_layers
from core.app.app_qt.app_state import StepId
from core.app.app_qt.qt_base import AnimatedProgressBar, Dialogs, QtCore, QtWidgets, create_step_header, pyqtSignal, qt_enum
from core.app.app_qt.results_map import ResultsMapWidget


class ReviewWorker(QtCore.QThread if QtCore is not None else object):
    progress = pyqtSignal(int) if pyqtSignal else None
    done = pyqtSignal(str) if pyqtSignal else None

    def __init__(self, review, parent):
        super().__init__(parent)
        self.review = review
        self.stop_event = Event()
        self._phase = 1
        self._total_phases = 1
        self._overall = 0

    def _phase_started(self, _name, index, total):
        self._phase = index
        self._total_phases = total
        self._phase_progress(0)

    def _phase_progress(self, percent):
        fraction = max(0, min(100, percent)) / 100
        overall = min(99, int((self._phase - 1 + fraction) * 100 / self._total_phases))
        if overall > self._overall:
            self._overall = overall
            self.progress.emit(overall)

    def run(self):
        try:
            self.review.run(
                callbacks=PipelineCallbacks(phase_started=self._phase_started, phase_progress=self._phase_progress),
                stop_event=self.stop_event,
            )
        except Exception as exc:
            self.done.emit(str(exc))
        else:
            self.done.emit('')


class CentralityReviewStepWidget(QtWidgets.QWidget if QtWidgets is not None else object):
    next_requested = pyqtSignal() if pyqtSignal else None
    navigation_changed = pyqtSignal() if pyqtSignal else None

    def __init__(self, localizer, project_path, parent=None):
        super().__init__(parent)
        self.localizer = localizer
        self.review = CentralityReview(project_path)
        self._thread = None
        layout = QtWidgets.QVBoxLayout(self)
        header, _, _ = create_step_header(
            localizer.get_string('centrality_review_title'),
            current_step=StepId.CENTRALITY_REVIEW, localizer=localizer, parent=self,
        )
        layout.addWidget(header)
        self.map = ResultsMapWidget(localizer, self, edit_session=self.review.session, layers_on_left=True)
        self.map.edits_changed.connect(self._on_edits_changed)
        self.map_view = QtWidgets.QStackedWidget(self)
        self.map_view.addWidget(self.map)
        self.map_snapshot = QtWidgets.QLabel(self.map_view)
        ignored = qt_enum(QtWidgets.QSizePolicy, 'Ignored', 'Policy')
        self.map_snapshot.setSizePolicy(ignored, ignored)
        self.map_snapshot.setScaledContents(True)
        self.map_view.addWidget(self.map_snapshot)
        layout.addWidget(self.map_view, 1)
        self.progress = AnimatedProgressBar(self, sync_taskbar=False)
        layout.addWidget(self.progress)
        self.progress.hide()
        self.status = QtWidgets.QLabel(localizer.get_string('centrality_review_hint'), self)
        self.status.setWordWrap(True)
        layout.addWidget(self.status)
        self._load_map()

    def _load_map(self):
        output = self.review.root / 'processed/qgis_output'
        zones = output / 'model6_ZoneAssembler/zones.gpkg'
        heatmap = output / 'model5_UrbanCentrality/sector_all_intensity.tif'
        paths = [output / CENTRALITY_LAYERS[0], output / CENTRALITY_LAYERS[2], zones, heatmap]
        label_keys = ('outer_points', 'inner_points', 'traffic_zones', 'intensity')
        names = {
            path.stem: self.localizer.get_string('centrality_review_' + key)
            for path, key in zip(paths, label_keys)
        }
        project = create_qgis_project_for_layers(
            self.review.root, paths, 'pando_centrality_review', layer_names=names, points_above_zones=True,
            hidden_layer_stems=frozenset({heatmap.stem}),
        )
        loaded = project and project.suffix == '.qgs' and self.map.show_project(
            project, self.localizer.get_string('centrality_review_map'),
        )
        has_traffic_zones = loaded and any(
            layer.isValid() and Path(layer.source().split('|')[0]).resolve() == zones
            for layer in self.map.project.mapLayers().values()
        )
        self.map_ready = bool(loaded and self.map.target_layer.count() == 2 and (
            has_traffic_zones or self.review.changed_models()
        ))
        if not has_traffic_zones or not self.map_ready:
            self.status.setText(self.localizer.get_string('centrality_review_missing'))

    def is_running(self):
        return self._thread is not None

    def action_text(self):
        key = 'centrality_review_calculate' if self.review.changed_models() else 'button_next'
        return self.localizer.get_string(key)

    def _on_edits_changed(self):
        if self.review.changed_models():
            self.progress.hide()
            self.status.setText(self.localizer.get_string('centrality_review_hint'))
        else:
            self.status.setText(self.localizer.get_string('centrality_review_no_changes'))
        self.navigation_changed.emit()

    def proceed(self):
        if self.is_running() or not self.map_ready:
            return
        if not self.review.changed_models():
            self.next_requested.emit()
            return
        self._view_extent = self.map.canvas.extent()
        self._view_crs = self.map.canvas.mapSettings().destinationCrs()
        self._layer_visibility = {
            node.layer().source(): node.isVisible()
            for node in self.map.project.layerTreeRoot().findLayers() if node.layer()
        }
        # Model outputs are overwritten in place. Keep the map view in the
        # layout while releasing its providers and file handles.
        self.map_snapshot.setPixmap(self.map.grab())
        self.map_view.setCurrentWidget(self.map_snapshot)
        self.map.clear()
        self.progress.setValue(0)
        self.status.hide()
        self.progress.show()
        self.progress.start_animation()
        self._thread = ReviewWorker(self.review, self)
        self._thread.progress.connect(self.progress.setValue)
        self._thread.done.connect(self._finished)
        self.navigation_changed.emit()
        self._thread.start()

    def _finished(self, error):
        self._thread.wait()
        cancelled = self._thread.stop_event.is_set()
        self._thread.deleteLater()
        self._thread = None
        self.progress.stop_animation()
        if cancelled:
            return
        self.status.setText(self.localizer.get_string('centrality_review_hint'))
        self._load_map()
        for node in self.map.project.layerTreeRoot().findLayers():
            if node.layer() and node.layer().source() in self._layer_visibility:
                node.setItemVisibilityChecked(self._layer_visibility[node.layer().source()])
        if self.map.canvas.mapSettings().destinationCrs() == self._view_crs:
            self.map.canvas.setExtent(self._view_extent)
            self.map.canvas.refresh()
        self.map_view.setCurrentWidget(self.map)
        self.map_snapshot.clear()
        self.status.show()
        if error:
            self.progress.hide()
            self.navigation_changed.emit()
            Dialogs.error(self, self.localizer.get_string('centres_error'), error)
        else:
            self.progress.setValue(100)
            if self.map_ready:
                self.status.setText(self.localizer.get_string('centrality_review_complete'))
            self.navigation_changed.emit()

    def release_resources(self):
        self.map.clear()

    def cancel_processing(self):
        if self._thread is not None:
            self._thread.stop_event.set()
