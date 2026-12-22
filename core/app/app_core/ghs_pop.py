"""GHS-POP population tiles: which ones a project needs and how the models read them."""

import json
from functools import lru_cache
from pathlib import Path
from typing import Mapping, Optional
from xml.sax.saxutils import escape

from .download_files import GHS_POP_TILE_DIRECTORY
from .geofabrik import find_region_features, region_filename


GLOBAL_RASTER = "ghs_pop_global.tif"

# Pixel grid of ghs_pop_global.tif, from which core/scripts/tile_ghs_pop_global.py cuts the tiles.
WIDTH, HEIGHT = 432002, 213822
WEST, NORTH = -180.00041593133002, 89.09208317767579
PIXEL_WIDTH, PIXEL_HEIGHT = 0.0008333333300326821, 0.0008333333299795073

# Tiles are 10° x 10°. The tile grid starts 9 pixels north-west of the global raster,
# and the last column is slightly wider so that it reaches the eastern edge.
TILE_SIZE = 12000
TILE_OFFSET = -9
LAST_COLUMN, LAST_COLUMN_SIZE = 36, 12020

# Rows and columns with a tile. JRC provides none where there is no population.
_TILE_COLUMNS = {
    1: "8-12",
    2: "1-13 16 18 20-36",
    3: "1-36",
    4: "1-3 5-13 17-36",
    5: "6-13 15 18-34",
    6: "6-12 16-33",
    7: "1-3 7-12 17-35",
    8: "2-3 7-13 16-24 26-33 35-36",
    9: "2-3 9-14 17-24 26-36",
    10: "1-5 9-15 17 19-24 26 28-36",
    11: "1-5 11-16 18 20-25 28 30-36",
    12: "1 3-5 8 10-14 20-24 30-36",
    13: "10-13 17-18 20-22 26 30-34 36",
    14: "1 11-12 22 24-26 33 35-36",
    15: "11-13 15 34-35",
}
# JRC names these two tiles after rows 21 and 22, but they lie in rows 3 and 4.
_IRREGULAR_NAMES = {(3, 36): "R21_C36", (4, 36): "R22_C36"}

# The GADM layers reach 50 km (EPSG:3857) beyond the OSM regions, about 0.45°.
MARGIN_DEGREES = 0.45


def _tile_windows() -> dict[str, tuple[int, int, int, int]]:
    """Return column offset, row offset, width and height in global pixels per tile file."""
    windows = {}
    for row, columns in _TILE_COLUMNS.items():
        for part in columns.split():
            first, _, last = part.partition("-")
            for column in range(int(first), int(last or first) + 1):
                tile_id = _IRREGULAR_NAMES.get((row, column), f"R{row}_C{column}")
                windows[f"ghs_pop_global_{tile_id}.tif"] = (
                    (column - 1) * TILE_SIZE + TILE_OFFSET,
                    (row - 1) * TILE_SIZE + TILE_OFFSET,
                    LAST_COLUMN_SIZE if column == LAST_COLUMN else TILE_SIZE,
                    TILE_SIZE,
                )
    return windows


TILE_WINDOWS = _tile_windows()


def tiles_for_geometry(geometry) -> tuple[str, ...]:
    """Return the tiles that a WGS84 geometry and its surrounding margin touch."""
    from shapely.geometry import box
    from shapely.prepared import prep

    prepared = prep(geometry)
    names = []
    for name, (x, y, width, height) in TILE_WINDOWS.items():
        west, north = WEST + x * PIXEL_WIDTH, NORTH - y * PIXEL_HEIGHT
        area = box(
            west - MARGIN_DEGREES,
            north - height * PIXEL_HEIGHT - MARGIN_DEGREES,
            west + width * PIXEL_WIDTH + MARGIN_DEGREES,
            north + MARGIN_DEGREES,
        )
        if prepared.intersects(area):
            names.append(name)
    return tuple(names)


def _region_keys(step_data: Mapping[str, object]) -> tuple[tuple[str, str, str], ...]:
    """Return OSM id, download URL and file name of each selected region."""
    references = step_data.get("pbf_references") or step_data.get("download_jobs") or []
    if not references and step_data.get("user_pbf_path"):
        references = [{"path": step_data["user_pbf_path"]}]
    return tuple(
        (str(item.get("osm_id") or ""), str(item.get("url") or ""), region_filename(item))
        for item in references
        if isinstance(item, Mapping)
    )


@lru_cache(maxsize=32)
def _tiles_for_regions(index_path: Path, _index_mtime: int, regions: tuple) -> Optional[tuple[str, ...]]:
    from shapely.geometry import shape
    from shapely.ops import unary_union
    from shapely.validation import make_valid

    features = json.loads(index_path.read_text(encoding="utf-8")).get("features", [])
    geometries = []
    for osm_id, url, filename in regions:
        matches = find_region_features(features, {"osm_id": osm_id, "url": url, "filename": filename})
        if not matches:
            return None
        geometries.extend(make_valid(shape(feature["geometry"])) for feature in matches)
    return tiles_for_geometry(unary_union(geometries))


def required_tiles(root: Path, step_data: Mapping[str, object]) -> tuple[str, ...]:
    """Return the tiles needed for the selected OSM regions.

    Without a selection there are none. If a region is not in the Geofabrik index, its
    location is unknown and all tiles are returned.
    """
    regions = _region_keys(step_data)
    if not regions:
        return ()
    index_path = Path(root) / "core" / "data" / "osm" / "geofabrik-index.json"
    try:
        tiles = _tiles_for_regions(index_path, index_path.stat().st_mtime_ns, regions)
    except (OSError, ValueError):
        tiles = None
    return tuple(TILE_WINDOWS) if tiles is None else tiles


def missing_tiles(root: Path, tiles) -> list[str]:
    directory = Path(root) / "core" / "data" / "ghs_pop" / GHS_POP_TILE_DIRECTORY
    present = {path.name for path in directory.glob("*.tif") if path.stat().st_size > 0}
    return [name for name in tiles if name not in present]


def global_raster(root: Path) -> Path:
    return Path(root) / "core" / "data" / "ghs_pop" / GLOBAL_RASTER


def write_mosaic(root: Path, tiles, target: Path) -> Path:
    """Write a GDAL virtual raster that shows the tiles on the grid of the global raster."""
    directory = Path(root).resolve() / "core" / "data" / "ghs_pop" / GHS_POP_TILE_DIRECTORY
    sources = []
    for name in tiles:
        x, y, width, height = TILE_WINDOWS[name]
        left, top = max(0, x), max(0, y)
        columns, rows = min(WIDTH, x + width) - left, min(HEIGHT, y + height) - top
        sources.append(
            "    <SimpleSource>\n"
            f'      <SourceFilename relativeToVRT="0">{escape(str(directory / name))}</SourceFilename>\n'
            "      <SourceBand>1</SourceBand>\n"
            f'      <SourceProperties RasterXSize="{width}" RasterYSize="{height}" '
            'DataType="Float32" BlockXSize="256" BlockYSize="256"/>\n'
            f'      <SrcRect xOff="{left - x}" yOff="{top - y}" xSize="{columns}" ySize="{rows}"/>\n'
            f'      <DstRect xOff="{left}" yOff="{top}" xSize="{columns}" ySize="{rows}"/>\n'
            "    </SimpleSource>\n"
        )
    target = Path(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        f'<VRTDataset rasterXSize="{WIDTH}" rasterYSize="{HEIGHT}">\n'
        '  <SRS dataAxisToSRSAxisMapping="2,1">EPSG:4326</SRS>\n'
        f"  <GeoTransform>{WEST!r}, {PIXEL_WIDTH!r}, 0, {NORTH!r}, 0, {-PIXEL_HEIGHT!r}</GeoTransform>\n"
        '  <VRTRasterBand dataType="Float32" band="1">\n'
        "    <NoDataValue>0</NoDataValue>\n"
        + "".join(sources)
        + "  </VRTRasterBand>\n</VRTDataset>\n",
        encoding="utf-8",
    )
    return target


def prepare_population_raster(root: Path, step_data: Mapping[str, object], target: Path, log=print) -> Path:
    """Return the raster for Model 1: the needed tiles, or an existing global raster."""
    tiles = required_tiles(root, step_data)
    if tiles and not missing_tiles(root, tiles):
        log(f"GHS-POP: {len(tiles)} Rasterkachel(n) für die OSM-Auswahl werden verwendet.")
        return write_mosaic(root, tiles, target)
    return global_raster(root)
