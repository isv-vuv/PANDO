import ast
import json
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from core.locales import localizer
from core.locales.message_translation import translate_message, without_german_road_terms
from core.locales.messages_en import MESSAGES_EN

ROOT = Path(__file__).resolve().parents[1]
GERMAN = re.compile(
    r"[äöüßÄÖÜ]|\b(Schritt|Bezirke?|Strecken?|Anbindung(en)?|Knoten|Fehler|Einw|und|wird|nicht|der|die|das)\b"
)


def _tuples(path, name):
    tree = ast.parse((ROOT / path).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == name:
            return ast.literal_eval(node.value)
    raise AssertionError(f"{name} not found in {path}")


class EnglishMessagesTest(unittest.TestCase):
    def tearDown(self):
        localizer.set_language("de")

    def test_locale_files_have_the_same_keys_and_placeholders(self):
        german, english = (
            json.loads((ROOT / f"core/locales/{lang}.json").read_text(encoding="utf-8")) for lang in ("de", "en")
        )
        self.assertEqual(german.keys(), english.keys())
        for key, text in german.items():
            fields = [set(re.findall(r"\{(\w+)", value)) for value in (text, english[key])]
            self.assertEqual(*fields, key)

    def test_catalog_keeps_all_placeholders(self):
        for german, english in MESSAGES_EN.items():
            self.assertEqual(german.count("{}"), english.count("{}"), german)

    def test_german_ui_shows_source_text(self):
        localizer.set_language("de")
        for text in ("[08:56:55] [INFO] Warnung: a.net nicht gefunden.", "Oberzentrum", "Schritt 2: PBF-Daten"):
            self.assertEqual(translate_message(text), text)

    def test_every_catalog_entry_is_found(self):
        for german, english in MESSAGES_EN.items():
            values = [f"x{i}" for i in range(german.count("{}"))]
            self.assertEqual(
                translate_message(german.format(*values), "en"), " ".join(english.format(*values).split())
            )

    def test_log_prefix_indent_and_nested_messages(self):
        self.assertEqual(
            translate_message("[08:56:55] [INFO] Warnung: a.net nicht gefunden.", "en"),
            "[08:56:55] [INFO] Warning: a.net not found.",
        )
        self.assertEqual(
            translate_message("Fehler in der Pipeline: Osmium-Ausführung wurde abgebrochen.\nabc", "en"),
            "Error in the pipeline: Osmium execution was cancelled.\nabc",
        )
        self.assertEqual(translate_message("Unknown text", "en"), "Unknown text")

    def test_error_text_inside_a_locale_text(self):
        localizer.set_language("en")
        text = localizer.get_string("step3_import_failed", error="Projektpfad fehlt")
        self.assertEqual(text, "Error while loading the grid settings: Project path missing")

    def test_visum_progress_titles(self):
        for _trigger, title, substep, *_ in _tuples("core/app/app_qt/steps/step_visum.py", "PROGRESS_MILESTONES"):
            for text in (title, substep):
                self.assertIsNone(GERMAN.search(translate_message(text, "en")), text)

    def test_legend_labels(self):
        for path in (ROOT / "core/scripts/qgis/styles").glob("*.qml"):
            for element in ET.parse(path).iter():
                if element.tag in ("category", "item", "rule") and element.get("label"):
                    label = element.get("label").replace("Einw./ha", "Einw./Rasterzelle")
                    self.assertIsNone(GERMAN.search(translate_message(label, "en")), f"{path.name}: {label}")
        self.assertEqual(translate_message("Oberzentrum", "en"), "Higher-order centre")

    def test_road_descriptions(self):
        text = 'Primary: Major road (e.g. 10.000 veh / day, "Bundesstraße")'
        self.assertEqual(without_german_road_terms(text), text)
        localizer.set_language("en")
        self.assertEqual(without_german_road_terms(text), "Primary: Major road (e.g. 10.000 veh / day)")
        self.assertEqual(without_german_road_terms('Motorway ("Autobahn")'), "Motorway")


if __name__ == "__main__":
    unittest.main()
