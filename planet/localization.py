"""Small, dependency-free localization runtime for the Living Planet UI."""
from __future__ import annotations

import json
import locale as system_locale
import os
import sys
from datetime import date, datetime
from pathlib import Path

LANGUAGES = {
    "ru": "Русский", "en": "English", "es": "Español", "zh-CN": "简体中文",
    "pt-BR": "Português do Brasil", "de": "Deutsch", "fr": "Français",
    "ja": "日本語", "ko": "한국어", "it": "Italiano",
}
DEFAULT_LANGUAGE = "en"
CATALOG_CATEGORIES = ("menu", "settings", "launcher", "interface", "ai", "game")
CATALOG_VERSION = 1


def application_root() -> Path:
    """Return the folder that contains config.json and localization/ in source or frozen builds."""
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parents[1]


def detect_system_language() -> str:
    """Map a system locale to one of the supported app languages."""
    candidates = [os.environ.get("LC_ALL"), os.environ.get("LC_MESSAGES"), os.environ.get("LANG")]
    try:
        candidates.append(system_locale.getlocale()[0])
    except (ValueError, TypeError):
        pass
    for candidate in candidates:
        if not candidate:
            continue
        value = str(candidate).split(".", 1)[0].split("@", 1)[0].replace("_", "-")
        lower = value.lower()
        if lower in ("zh-cn", "zh-sg"):
            return "zh-CN"
        if lower in ("pt-br",):
            return "pt-BR"
        short = lower.split("-", 1)[0]
        match = next((code for code in LANGUAGES if code.lower() == short), None)
        if match:
            return match
        if short.startswith("russian"):
            return "ru"
        if short.startswith("english"):
            return "en"
        if short.startswith("spanish"):
            return "es"
        if short.startswith("german"):
            return "de"
        if short.startswith("french"):
            return "fr"
        if short.startswith("japanese"):
            return "ja"
        if short.startswith("korean"):
            return "ko"
        if short.startswith("italian"):
            return "it"
        if "brazil" in lower or "brasil" in lower:
            return "pt-BR"
        if "china" in lower or "simplified" in lower:
            return "zh-CN"
    return DEFAULT_LANGUAGE


def _plural_category(language: str, count: int) -> str:
    n = abs(int(count))
    if language == "ru":
        if n % 10 == 1 and n % 100 != 11:
            return "one"
        if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
            return "few"
        return "many"
    if language in ("zh-CN", "ja", "ko"):
        return "other"
    if language == "fr":
        return "one" if n == 1 else "other"
    return "one" if n == 1 else "other"


def _format_number(value, decimals=0, language="en") -> str:
    text = f"{value:,.{max(0, int(decimals))}f}"
    decimal = "."
    group = ","
    if language in ("de", "it", "es", "pt-BR"):
        decimal, group = ",", "."
    elif language == "ru":
        decimal, group = ",", "\u00a0"
    elif language == "fr":
        decimal, group = ",", "\u202f"
    if decimal != ".":
        text = text.replace(",", "\x00").replace(".", decimal).replace("\x00", group)
    elif group != ",":
        text = text.replace(",", group)
    return text


class Localization:
    """Loads locale catalogs with English fallback and missing-key diagnostics."""

    def __init__(self, project_root, language=DEFAULT_LANGUAGE):
        self.project_root = Path(project_root)
        self.catalog_root = self.project_root / "localization"
        self.missing_keys: set[str] = set()
        self.load_errors: list[str] = []
        self.catalogs: dict[str, dict[str, str | dict]] = {}
        self.language = DEFAULT_LANGUAGE
        self._load_catalogs()
        self.set_language(language)

    def _load_catalogs(self):
        for language in LANGUAGES:
            messages = {}
            for category in CATALOG_CATEGORIES:
                path = self.catalog_root / language / f"{category}.json"
                try:
                    data = json.loads(path.read_text(encoding="utf-8"))
                    if data.get("catalog_version") != CATALOG_VERSION:
                        raise ValueError("unsupported catalog_version")
                    if data.get("language") != language:
                        raise ValueError("language metadata does not match directory")
                    entries = data.get("messages")
                    if not isinstance(entries, dict):
                        raise ValueError("messages must be an object")
                    messages.update({f"{category}.{key}": value for key, value in entries.items()})
                except FileNotFoundError:
                    self.load_errors.append(f"missing catalog: {path.relative_to(self.project_root)}")
                except (OSError, UnicodeError, ValueError, json.JSONDecodeError) as exc:
                    self.load_errors.append(f"invalid catalog {path.relative_to(self.project_root)}: {exc}")
            self.catalogs[language] = messages

    def set_language(self, language):
        self.language = language if language in LANGUAGES else DEFAULT_LANGUAGE
        return self.language

    @property
    def language_name(self):
        return LANGUAGES[self.language]

    def font_path(self):
        """Bundled locale-specific fonts for CJK; other scripts use the system UI font."""
        fonts = {
            "zh-CN": "NotoSansCJKsc-Regular.otf",
            "ja": "NotoSansCJKjp-Regular.otf",
            "ko": "NotoSansCJKkr-Regular.otf",
        }
        name = fonts.get(self.language)
        path = self.catalog_root / "fonts" / name if name else None
        return path if path and path.is_file() else None

    def languages(self):
        return tuple((code, name) for code, name in LANGUAGES.items())

    def t(self, key, default=None, **values):
        value = self.catalogs.get(self.language, {}).get(key)
        if value is None:
            self.missing_keys.add(key)
            value = self.catalogs.get(DEFAULT_LANGUAGE, {}).get(key)
        if value is None:
            return str(default) if default is not None else key
        if isinstance(value, dict):
            if "count" in values:
                value = value.get(_plural_category(self.language, values["count"]), value.get("other", key))
            else:
                value = value.get("other", key)
        try:
            return str(value).format_map(_SafeFormat(values))
        except (ValueError, TypeError):
            self.missing_keys.add(key)
            return str(value)

    def number(self, value, decimals=0):
        return _format_number(value, decimals, self.language)

    def date(self, value):
        if isinstance(value, str):
            try:
                value = datetime.fromisoformat(value.replace("Z", "+00:00"))
            except ValueError:
                try:
                    value = date.fromisoformat(value)
                except ValueError:
                    return value
        if self.language == "en":
            return value.strftime("%b %d, %Y")
        if self.language in ("zh-CN", "ja"):
            return f"{value.year}年{value.month:02d}月{value.day:02d}日"
        if self.language == "ko":
            return f"{value.year}년 {value.month:02d}월 {value.day:02d}일"
        return value.strftime("%d/%m/%Y")


class _SafeFormat(dict):
    def __missing__(self, key):
        return "{" + key + "}"
