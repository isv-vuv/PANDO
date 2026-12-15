"""Versioned, shared GADM country packages."""

import re
import sqlite3
from pathlib import Path

from .download_files import download_file


VERSION = "4.1"
DOWNLOAD_ROOT = f"https://geodata.ucdavis.edu/gadm/gadm{VERSION}/gpkg/"


def country_package(data_root: Path, code: str) -> Path:
    if not re.fullmatch(r"[A-Z]{3}", code):
        raise ValueError(f"Invalid GADM country code: {code}")
    return data_root / "gadm" / VERSION / f"gadm{VERSION.replace('.', '')}_{code}.gpkg"


def package_layers(path: Path, *, thorough: bool = False) -> dict[int, str]:
    """Return the available administrative levels of a local GeoPackage."""
    try:
        # A partial SQLite file can still contain a readable catalog.
        with path.open("rb") as stream:
            header = stream.read(100)
            page_size = int.from_bytes(header[16:18], "big")
            page_count = int.from_bytes(header[28:32], "big")
            if header[:16] != b"SQLite format 3\0" or not page_count:
                return {}
            if (65536 if page_size == 1 else page_size) * page_count != stream.seek(0, 2):
                return {}
        connection = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
        try:
            if thorough and connection.execute("PRAGMA quick_check").fetchall() != [("ok",)]:
                return {}
            tables = connection.execute(
                "SELECT table_name FROM gpkg_contents WHERE data_type = 'features'"
            )
            layers = {}
            for (table,) in tables:
                columns = {
                    row[0] for row in connection.execute("SELECT name FROM pragma_table_info(?)", (table,))
                }
                for level in reversed(range(6)):
                    names = {f"NAME_{level}", "COUNTRY"} if level == 0 else {f"NAME_{level}"}
                    if f"GID_{level}" in columns and names & columns:
                        layers[level] = table
                        break
            return layers if 0 in layers else {}
        finally:
            connection.close()
    except (OSError, sqlite3.Error):
        return {}


def download_country(data_root: Path, code: str, **kwargs) -> None:
    path = country_package(data_root, code)
    if not package_layers(path):
        download_file(
            DOWNLOAD_ROOT + path.name,
            path,
            validate=lambda candidate: bool(package_layers(candidate, thorough=True)),
            **kwargs,
        )
