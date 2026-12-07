#!/usr/bin/env python3
"""Build the English and translated MyrddinOS sites into one GitHub Pages artifact.

The English site is built from docs/ at the site root. Each translated site is
built from a staged copy of docs/ with i18n/<code>/docs/ overlaid, and written to
/<code>/.

Each language gets its own Zensical config, theme language, navigation, search
index and sitemap. The final site directory is assembled for a single Pages
deployment.
"""

from __future__ import annotations

import copy
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

import tomli_w

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"
OVERRIDES_DIR = ROOT / "overrides"
I18N_DIR = ROOT / "i18n"
STAGING_DIR = ROOT / ".i18n"
SITE_DIR = ROOT / "site"
BASE_CONFIG = ROOT / "zensical.toml"

SITE_ORIGIN = "https://www.myrddinos.org"

# English is the default language at the site root. Every additional language
# is built below its locale prefix.
LANGUAGES = [
    {"code": "en", "name": "English", "prefix": "/"},
    {"code": "cy", "name": "Cymraeg", "prefix": "/cy/"},
    {"code": "kw", "name": "Kernewek", "prefix": "/kw/"},
    {"code": "gv", "name": "Gaelg", "prefix": "/gv/"},
    {"code": "br", "name": "Brezhoneg", "prefix": "/br/"},
    {"code": "eu", "name": "Euskara", "prefix": "/eu/"},
    {"code": "ga", "name": "Gaeilge", "prefix": "/ga/"},
    {"code": "gd", "name": "Gàidhlig", "prefix": "/gd/"},
]


def run(command: list[str]) -> None:
    print("+ " + " ".join(command), flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def load_base_config() -> dict:
    with BASE_CONFIG.open("rb") as handle:
        return tomllib.load(handle)


def translate_nav(nav: list, labels: dict[str, str]) -> list:
    """Translate navigation labels while keeping the page paths unchanged."""
    translated = []
    for item in nav:
        if not isinstance(item, dict):
            translated.append(item)
            continue

        new_item = {}
        for label, value in item.items():
            new_label = labels.get(label, label)
            if isinstance(value, list):
                new_item[new_label] = translate_nav(value, labels)
            else:
                new_item[new_label] = value
        translated.append(new_item)
    return translated


def zensical_command() -> list[str]:
    # Use the interpreter running this script so the pinned virtual environment
    # is used locally and in CI, without depending on PATH.
    return [sys.executable, "-m", "zensical"]


def build_language(base_config: dict, language: dict) -> Path:
    code = language["code"]
    lang_dir = STAGING_DIR / code
    if lang_dir.exists():
        shutil.rmtree(lang_dir)

    docs_dir = lang_dir / "docs"
    overrides_dir = lang_dir / "overrides"
    shutil.copytree(DOCS_DIR, docs_dir)
    shutil.copytree(OVERRIDES_DIR, overrides_dir)

    translation_dir = I18N_DIR / code
    if code != "en" and translation_dir.exists():
        translated_docs = translation_dir / "docs"
        if translated_docs.exists():
            shutil.copytree(translated_docs, docs_dir, dirs_exist_ok=True)
        translated_overrides = translation_dir / "overrides"
        if translated_overrides.exists():
            shutil.copytree(translated_overrides, overrides_dir, dirs_exist_ok=True)

    config = copy.deepcopy(base_config)
    project = config["project"]
    project["docs_dir"] = "docs"
    project["site_dir"] = "site"
    project["site_url"] = SITE_ORIGIN + language["prefix"]

    theme = project["theme"]
    theme["custom_dir"] = "overrides"

    extra = project["extra"]
    extra["lang"] = code

    if code != "en":
        site_file = translation_dir / "site.toml"
        with site_file.open("rb") as handle:
            site = tomllib.load(handle)

        project["site_description"] = site["site_description"]
        project["copyright"] = site["copyright"]
        theme["language"] = site.get("theme_language", code)

        nav_labels = site.get("nav", {})
        if nav_labels:
            project["nav"] = translate_nav(project["nav"], nav_labels)

        for key, value in site.get("hero", {}).items():
            extra[f"hero_{key}"] = value

    config_path = lang_dir / "zensical.toml"
    with config_path.open("wb") as handle:
        tomli_w.dump(config, handle)

    run(zensical_command() + ["build", "--clean", "-f", str(config_path)])
    return lang_dir / "site"


def main() -> int:
    STAGING_DIR.mkdir(exist_ok=True)
    base_config = load_base_config()

    outputs: dict[str, Path] = {}
    for language in LANGUAGES:
        code = language["code"]
        print(f"\n=== Building {language['name']} ({code}) ===", flush=True)
        outputs[code] = build_language(base_config, language)

    if SITE_DIR.exists():
        shutil.rmtree(SITE_DIR)
    shutil.copytree(outputs["en"], SITE_DIR)
    for language in LANGUAGES[1:]:
        shutil.copytree(outputs[language["code"]], SITE_DIR / language["code"])

    # Pages Actions serves the artifact directly, but the marker keeps the
    # output safe if it is ever served by a Jekyll-based Pages build.
    (SITE_DIR / ".nojekyll").write_text("", encoding="utf-8")

    print("\nBuilt site:")
    for language in LANGUAGES:
        print(f"  {language['name']}: {language['prefix']}")
    print(f"\nPreview: {sys.executable} -m http.server 8000 --directory site")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
