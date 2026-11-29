"""Validate locale catalog shape, key parity, UTF-8, and format placeholders."""
from __future__ import annotations
import ast
import json
import sys
from pathlib import Path
if hasattr(sys.stdout,"reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
from string import Formatter

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from planet.localization import CATALOG_CATEGORIES, CATALOG_VERSION, LANGUAGES

class DuplicateKeyError(ValueError):
    pass

def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise DuplicateKeyError(f"duplicate JSON key: {key}")
        result[key] = value
    return result

def forms(value):
    return value.values() if isinstance(value, dict) else (value,)

def placeholders(text):
    try:
        return {field for _, field, _, _ in Formatter().parse(text) if field}
    except ValueError as exc:
        raise ValueError(f"invalid format string {text!r}: {exc}") from exc

def main():
    errors = []
    loaded = {}
    for language in LANGUAGES:
        loaded[language] = {}
        for category in CATALOG_CATEGORIES:
            path = ROOT / "localization" / language / f"{category}.json"
            try:
                data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_pairs)
            except Exception as exc:
                errors.append(f"{language}/{category}: cannot read valid UTF-8 JSON: {exc}")
                continue
            if data.get("catalog_version") != CATALOG_VERSION:
                errors.append(f"{language}/{category}: catalog_version must be {CATALOG_VERSION}")
            if data.get("language") != language:
                errors.append(f"{language}/{category}: language metadata mismatch")
            if data.get("category") != category:
                errors.append(f"{language}/{category}: category metadata mismatch")
            messages = data.get("messages")
            if not isinstance(messages, dict):
                errors.append(f"{language}/{category}: messages must be an object")
                continue
            loaded[language].update({f"{category}.{key}": value for key, value in messages.items()})
    reference = loaded.get("en", {})
    for language, catalog in loaded.items():
        missing = sorted(reference.keys() - catalog.keys())
        extra = sorted(catalog.keys() - reference.keys())
        if missing:
            errors.append(f"{language}: missing {len(missing)} key(s): {', '.join(missing[:20])}")
        if extra:
            errors.append(f"{language}: has {len(extra)} extra key(s): {', '.join(extra[:20])}")
        for key in reference.keys() & catalog.keys():
            base_forms = list(forms(reference[key]))
            translated_forms = list(forms(catalog[key]))
            base_placeholders = set().union(*(placeholders(v) for v in base_forms if isinstance(v, str)))
            for translated in translated_forms:
                if not isinstance(translated, str):
                    errors.append(f"{language}:{key}: translation forms must be strings")
                    continue
                if placeholders(translated) != base_placeholders:
                    errors.append(f"{language}:{key}: placeholder mismatch; expected {sorted(base_placeholders)}, found {sorted(placeholders(translated))}")
    for source in [ROOT / "main.py", *sorted((ROOT / "planet").glob("*.py"))]:
        try:
            tree = ast.parse(source.read_text(encoding="utf-8"), filename=str(source))
        except (OSError, UnicodeError, SyntaxError) as exc:
            errors.append(f"cannot audit localization calls in {source.relative_to(ROOT)}: {exc}")
            continue
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Attribute) or node.func.attr != "t" or not node.args:
                continue
            key = node.args[0]
            if isinstance(key, ast.Constant) and isinstance(key.value, str):
                lookup = "game.window." + key.value if isinstance(node.func.value, ast.Name) and node.func.value.id == "self" else key.value
                if lookup not in reference:
                    errors.append(f"{source.relative_to(ROOT)}:{node.lineno}: missing localization key {lookup}")
    for language in LANGUAGES:
        manual = ROOT / "docs" / "index.html" if language == "ru" else ROOT / "docs" / "i18n" / language / "index.html"
        try:
            page = manual.read_text(encoding="utf-8")
            if f'<html lang="{language}">' not in page:
                errors.append(f"{manual.relative_to(ROOT)}: html lang does not match {language}")
            if 'id="manual-language"' not in page or 'addEventListener' not in page:
                errors.append(f"{manual.relative_to(ROOT)}: working manual language selector is missing")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{manual.relative_to(ROOT)}: localized offline help is missing or unreadable: {exc}")
    total = len(reference)
    print(f"Locales: {len(LANGUAGES)}/{len(LANGUAGES)}; starter keys: {total}; categories: {', '.join(CATALOG_CATEGORIES)}")
    for language, name in LANGUAGES.items():
        count = len(loaded.get(language, {}))
        print(f"{language:5} {count:4}/{total:4} keys — {name}")
    if errors:
        print("\nLocalization validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Localization catalogs are structurally complete.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
