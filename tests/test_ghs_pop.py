"""Selection, download target and mosaic of the GHS-POP tiles."""

import json
import tempfile
import unittest
import xml.etree.ElementTree as ElementTree
from pathlib import Path
from unittest import mock

from shapely.geometry import box, mapping

from core.app.app_core import ghs_pop, pipeline
from core.app.app_core.download_files import get_dataset_target_path


def _region(osm_id, folder, geometry):
    name = osm_id.rsplit("/", 1)[-1]
    return {
        "properties": {
            "id": osm_id,
            "name": name,
            "urls": {"pbf": f"https://download.geofabrik.de/{folder}/{name}-latest.osm.pbf"},
        },
        "geometry": mapping(geometry),
    }


class GhsPopTileTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        index = self.root / "core/data/osm/geofabrik-index.json"
        index.parent.mkdir(parents=True)
        index.write_text(json.dumps({"features": [
            _region("austria", "europe", box(12, 47, 16, 48)),
            _region("us", "north-america", box(-120, 30, -80, 45)),
            _region("georgia", "europe", box(42, 41.5, 46, 43)),
            _region("us/georgia", "north-america/us", box(-85, 31, -82, 34)),
        ]}), encoding="utf-8")

    def _tiles(self, **reference):
        return set(ghs_pop.required_tiles(self.root, {"download_jobs": [reference]}))

    def _create(self, names):
        for name in names:
            path = get_dataset_target_path(name, self.root / "core/data")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b"tile")

    def test_region_inside_one_tile_needs_only_that_tile(self):
        self.assertEqual(ghs_pop.tiles_for_geometry(box(12, 51, 14, 52)), ("ghs_pop_global_R4_C20.tif",))

    def test_margin_adds_the_neighbouring_tile(self):
        self.assertEqual(
            set(ghs_pop.tiles_for_geometry(box(10.2, 51, 14, 52))),
            {"ghs_pop_global_R4_C19.tif", "ghs_pop_global_R4_C20.tif"},
        )

    def test_irregular_jrc_names_are_used_in_the_far_east(self):
        self.assertEqual(ghs_pop.tiles_for_geometry(box(175, 65, 176, 66)), ("ghs_pop_global_R21_C36.tif",))
        self.assertEqual(ghs_pop.tiles_for_geometry(box(175, 52, 176, 53)), ("ghs_pop_global_R22_C36.tif",))

    def test_regions_are_matched_exactly(self):
        # "us" is part of "austria", and two regions share the name "georgia".
        self.assertEqual(self._tiles(osm_id="austria"), {"ghs_pop_global_R5_C20.tif"})
        self.assertEqual(self._tiles(osm_id="us/georgia"), {"ghs_pop_global_R6_C10.tif"})

    def test_gadm_clip_uses_exactly_the_selected_regions(self):
        def bounds(**reference):
            with mock.patch.object(pipeline, "tool_root", return_value=str(self.root)):
                return pipeline.get_osm_download_geometry(
                    self.root / "project", {"pbf_references": [reference]}, log_fn=lambda _text: None,
                )[1]

        self.assertEqual(bounds(osm_id="austria", filename="austria-latest.osm.pbf"), (12, 47, 16, 48))
        self.assertEqual(bounds(osm_id="georgia", filename="georgia-latest.osm.pbf"), (42, 41.5, 46, 43))
        self.assertIsNone(bounds(osm_id="atlantis", filename="atlantis-latest.osm.pbf"))

    def test_region_is_found_by_dated_file_name(self):
        self.assertEqual(
            set(ghs_pop.required_tiles(self.root, {"pbf_references": [{"path": "2026-07-29_austria.osm.pbf"}]})),
            self._tiles(osm_id="austria"),
        )

    def test_unknown_region_needs_all_tiles_and_no_selection_needs_none(self):
        self.assertEqual(self._tiles(osm_id="atlantis"), set(ghs_pop.TILE_WINDOWS))
        self.assertEqual(ghs_pop.required_tiles(self.root, {}), ())

    def test_tiles_are_preferred_and_global_raster_is_the_fallback(self):
        selection = {"download_jobs": [{"osm_id": "austria"}]}
        target = self.root / "mosaic.vrt"
        self.assertEqual(
            ghs_pop.prepare_population_raster(self.root, selection, target, log=lambda _text: None),
            ghs_pop.global_raster(self.root),
        )
        self._create(["ghs_pop_global_R5_C20.tif"])
        self.assertEqual(
            ghs_pop.prepare_population_raster(self.root, selection, target, log=lambda _text: None), target,
        )

    def test_mosaic_keeps_the_grid_of_the_global_raster(self):
        names = ["ghs_pop_global_R2_C1.tif", "ghs_pop_global_R5_C20.tif", "ghs_pop_global_R8_C36.tif"]
        dataset = ElementTree.parse(ghs_pop.write_mosaic(self.root, names, self.root / "mosaic.vrt")).getroot()
        self.assertEqual((dataset.get("rasterXSize"), dataset.get("rasterYSize")), ("432002", "213822"))
        west, central, east = (
            {key: int(value) for key, value in element.attrib.items()} for element in dataset.iter("DstRect")
        )
        self.assertEqual(west, {"xOff": 0, "yOff": 11991, "xSize": 11991, "ySize": 12000})
        self.assertEqual(central, {"xOff": 227991, "yOff": 47991, "xSize": 12000, "ySize": 12000})
        self.assertEqual(east["xOff"] + east["xSize"], 432002)


if __name__ == "__main__":
    unittest.main()
