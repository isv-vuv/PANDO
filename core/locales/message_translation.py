"""Translate German source messages when they are shown in the English UI."""
from __future__ import annotations

import re
from functools import lru_cache
from string import Formatter

from core.locales.messages_en import MESSAGES_EN

# "[08:56:55] [INFO] ", with either part optional.
_LOG_PREFIX = re.compile(r"^(?:\[\d{2}:\d{2}:\d{2}\]\s*)?(?:\[(?:INFO|WARNING|WARN|ERROR|DEBUG|CRITICAL)\]\s*)?")
_MAX_DEPTH = 3


def _normalize(text: str) -> str:
    return " ".join(text.split())


def _split_template(template: str) -> list[tuple[str, str | None]]:
    """Return (literal text, following field name) pairs; plain {} are numbered."""
    parts = []
    number = 0
    for literal, field, _spec, _conversion in Formatter().parse(template):
        if field == "":
            field = str(number)
            number += 1
        parts.append((literal, field))
    return parts


class _Template:
    def __init__(self, german: str, english: str):
        self.fields = []
        pattern = ""
        literals = []
        for literal, field in _split_template(_normalize(german)):
            literals.append(literal)
            pattern += re.escape(literal)
            if field is not None:
                self.fields.append(field)
                pattern += "(.*?)"
        self.regex = re.compile(pattern, re.DOTALL)
        # A cheap check that avoids most regular expression calls.
        self.anchor = max(literals, key=len)
        self.weight = sum(map(len, literals))
        self.english = _split_template(english)

    def translate(self, text: str, depth: int) -> str | None:
        if self.anchor not in text:
            return None
        match = self.regex.fullmatch(text)
        if match is None:
            return None
        values = {}
        for field, value in zip(self.fields, match.groups()):
            values.setdefault(field, _translate_text(value, depth + 1))
        return "".join(
            literal + (values.get(field, "") if field is not None else "")
            for literal, field in self.english
        )


def _build(pairs) -> tuple[dict[str, str], list[_Template]]:
    exact, templates = {}, []
    for german, english in pairs:
        if "{" in german:
            templates.append(_Template(german, english))
        else:
            exact[_normalize(german)] = english
    # The most specific template wins, e.g. "Warnung: {} nicht gefunden." over "Warnung: {}".
    templates.sort(key=lambda template: template.weight, reverse=True)
    return exact, templates


@lru_cache(maxsize=1)
def _catalogs():
    """Source messages first, then texts from the locale files, e.g. in logs of earlier German runs."""
    from core.locales.localizer import _localizer

    german = _localizer.languages.get("de", {})
    english = _localizer.languages.get("en", {})
    locale_pairs = [
        (text, english[key]) for key, text in german.items()
        if key in english and text != english[key] and "<" not in text
        # Templates with hardly any fixed text would match unrelated messages.
        and len(re.sub(r"\{\w*\}|[\W\d_]", "", text)) >= 6
    ]
    return _build(MESSAGES_EN.items()), _build(locale_pairs)


def _translate_text(text: str, depth: int = 0) -> str:
    normalized = _normalize(text)
    if not normalized or depth > _MAX_DEPTH:
        return text
    for exact, templates in _catalogs():
        if normalized in exact:
            return exact[normalized]
        for template in templates:
            translated = template.translate(normalized, depth)
            if translated is not None:
                return translated
    return text


def _translate_line(line: str) -> str:
    prefix = _LOG_PREFIX.match(line).group(0)
    body = line[len(prefix):]
    indent = body[:len(body) - len(body.lstrip())]
    return prefix + indent + _translate_text(body.strip())


@lru_cache(maxsize=4096)
def _translate(text: str) -> str:
    if "\n" in text:
        return "\n".join(_translate_line(line) for line in text.split("\n"))
    return _translate_line(text)


def translate_message(text, language: str | None = None) -> str:
    """Return ``text`` in the UI language; German and unknown texts stay as they are."""
    text = str(text)
    if language is None:
        from core.locales.localizer import get_current_language
        language = get_current_language()
    return _translate(text) if language == "en" else text


def without_german_road_terms(description) -> str:
    """Drop German terms such as ("Autobahn") from English link type descriptions in the English UI."""
    from core.locales.localizer import get_current_language

    description = str(description)
    if get_current_language() != "en":
        return description
    return re.sub(r'\s*\("[^"]+"\)', "", description).replace(', "Bundesstraße")', ")")
