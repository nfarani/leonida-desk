"""Draw the share image (1200x630) for every article, or for the slugs given.

    python scripts/covers.py                  # all articles
    python scripts/covers.py <slug> [...]     # just these

Covers are drawn locally from the front matter (no model, no network). An editor-supplied hero image
is never replaced. Only `hero_media` changes in the front matter: the text, dates and status do not.
"""
import sys

import _path  # noqa: F401
from research.articles import all_articles, covers_dir, dump
from research.config import load_config
from research.covers import ensure_cover


def main(slugs: list[str]) -> None:
    cfg = load_config()
    for meta, body, path in all_articles(cfg):
        if slugs and meta["slug"] not in slugs:
            continue
        new = ensure_cover(meta, covers_dir(cfg))
        if new is meta:
            print(f"  kept   {meta['slug']} (editor's own image)")
            continue
        path.write_text(dump(new, body))
        print(f"  drawn  {meta['slug']}")


if __name__ == "__main__":
    main(sys.argv[1:])
