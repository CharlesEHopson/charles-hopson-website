#!/usr/bin/env python3
"""Apply targeted updates to the current Charles Hopson website source files.

Run this script from the root of the cloned charles-hopson-website repository.
It checks all expected source snippets before writing anything and creates
.timestamped .bak files next to each modified source file.
"""
from __future__ import annotations

from datetime import datetime
from pathlib import Path
import sys

ROOT = Path.cwd()
APP_PATH = ROOT / "src" / "App.jsx"
PERSONAL_PATH = ROOT / "src" / "PersonalPage.jsx"
CSS_PATH = ROOT / "src" / "styles.css"


def replace_once(text: str, old: str, new: str, label: str) -> str:
    count = text.count(old)
    if count != 1:
        raise ValueError(
            f"Expected exactly one match for {label}, found {count}. "
            "No files have been changed. Your local source may differ from the "
            "repository version this patch targets."
        )
    return text.replace(old, new, 1)


def main() -> int:
    missing = [str(p.relative_to(ROOT)) for p in (APP_PATH, PERSONAL_PATH, CSS_PATH) if not p.is_file()]
    if missing:
        print("Run this script from the website repository root. Missing:")
        for item in missing:
            print(f"  - {item}")
        return 1

    app = APP_PATH.read_text(encoding="utf-8")
    personal = PERSONAL_PATH.read_text(encoding="utf-8")
    css = CSS_PATH.read_text(encoding="utf-8")

    # 1. Move the Home-page photo snapshots/slideshow below the destination cards.
    app = replace_once(
        app,
        "      <PhotoSlideshow />\n\n      <section id=\"destinations\"",
        "      <section id=\"destinations\"",
        "Home-page slideshow's original position",
    )
    app = replace_once(
        app,
        "        </div>\n      </section>\n    </main>\n  );\n}\n\nfunction ProfilePlaceholder",
        "        </div>\n      </section>\n\n      <PhotoSlideshow />\n    </main>\n  );\n}\n\nfunction ProfilePlaceholder",
        "Home-page destination section ending",
    )

    # 2. Scroll the viewport to the top whenever hash navigation changes page.
    app = replace_once(
        app,
        "  useEffect(() => {\n"
        "    const updatePage = () => setPage(getPageFromHash());\n"
        "    window.addEventListener('hashchange', updatePage);\n"
        "    return () => window.removeEventListener('hashchange', updatePage);\n"
        "  }, []);",
        "  useEffect(() => {\n"
        "    const updatePage = () => setPage(getPageFromHash());\n"
        "    window.addEventListener('hashchange', updatePage);\n"
        "    return () => window.removeEventListener('hashchange', updatePage);\n"
        "  }, []);\n\n"
        "  useEffect(() => {\n"
        "    window.scrollTo({ top: 0, left: 0, behavior: 'smooth' });\n"
        "  }, [page]);",
        "page-change hash effect",
    )

    # 3. Add the requested Music Genres row to Favorite Things.
    personal = replace_once(
        personal,
        "    note: 'A place for writing ideas and character development.',\n"
        "  },\n"
        "  {\n"
        "    id: 'visual-art',",
        "    note: 'A place for writing ideas and character development.',\n"
        "  },\n"
        "  {\n"
        "    id: 'music-genres',\n"
        "    category: 'Music Genres',\n"
        "    items: ['Rock', 'Hip-Hop', 'R&B', 'Jazz', 'Pop', 'Lo-Fi', 'And more'],\n"
        "    note: 'A selection of music styles I enjoy, with more genres to add over time.',\n"
        "  },\n"
        "  {\n"
        "    id: 'visual-art',",
        "Creative Writing / Visual Art boundary",
    )

    # 4. Give the active theme control an explicit, high-contrast text color.
    css = replace_once(
        css,
        ".theme-button.is-active { background: var(--accent); color: var(--page-bg); }",
        ".theme-button.is-active { background: var(--accent); }\n"
        ":root:not([data-theme='dark']) .theme-button.is-active { color: #ffffff; }\n"
        ":root[data-theme='dark'] .theme-button.is-active { color: #101018; }",
        "active theme button rule",
    )

    # All checks passed; now create recoverable backups and write the three files.
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    updates = ((APP_PATH, app), (PERSONAL_PATH, personal), (CSS_PATH, css))
    for path, content in updates:
        backup = path.with_name(f"{path.name}.{stamp}.bak")
        backup.write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
        path.write_text(content, encoding="utf-8")
        print(f"Updated {path.relative_to(ROOT)} (backup: {backup.name})")

    print("\nApplied all four website adjustments successfully.")
    print("Next, run: mise exec -- npm run build")
    print("Then inspect the site locally before committing and pushing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
