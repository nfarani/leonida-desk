#!/usr/bin/env python3
"""Blog posts written from the editor's own notes and finds (operator decision, 10 Dec 2026).
No evidence packet and no gate: the editor reads every post and says when it goes up.

  python scripts/post.py new "Where to find every alligator nest" --bucket EVERGREEN
  python scripts/post.py check <slug>       # front matter + share image
  python scripts/post.py publish <slug> [<slug> ...]   # only when the editor says so; then scripts/deploy_site.sh
  python scripts/post.py list
"""
import argparse
import sys

import _path  # noqa: F401
from research import articles as A
from research.config import load_config
from research.covers import ensure_cover

BUCKETS = ("BREAKING", "DISCOVERY", "EXPLAINER", "EVERGREEN")
LABELS = ("CONFIRMED", "HIGH_CONFIDENCE_REPORT", "CREDIBLE_RUMOUR", "COMMUNITY_DISCOVERY", "THEORY",
          "SPECULATION", "FALSE_OR_DEBUNKED")
REQUIRED = ("title", "slug", "description", "author", "editorial_bucket", "status")


def problems(meta: dict, body: str) -> list[str]:
    out = [f"missing {k}" for k in REQUIRED if not meta.get(k)]
    if meta.get("editorial_bucket") not in BUCKETS:
        out.append(f"editorial_bucket must be one of {', '.join(BUCKETS)}")
    if meta.get("verification_status") not in (None, *LABELS):
        out.append(f"verification_status must be empty or one of {', '.join(LABELS)}")
    for s in meta.get("sources") or []:
        if not str(s.get("url", "")).startswith("http") or not s.get("name"):
            out.append(f"source needs a name and a full url: {s}")
    if meta.get("gate") == "DO_NOT_PUBLISH":
        out.append("the publication gate blocked this article (DO_NOT_PUBLISH): fix it and run article.py check")
    if len(A.prose(body).split()) < 80:
        out.append("the body is very short")
    return out


def cmd_new(args, cfg):
    slug = args.slug or A.slugify(args.title)
    pub = cfg["publishing"]["publication"]
    path = A.articles_dir(cfg) / f"{slug}.md"
    if path.exists():
        sys.exit(f"{path} already exists")
    meta = {
        "article_id": f"post-{slug}", "title": args.title, "slug": slug, "description": "",
        "hero_media": None,
        "author": pub["desk_reporter"] if args.section == "leonida" else pub["byline"],
        "published_at": None, "updated_at": None, "editorial_bucket": args.bucket,
        "verification_status": None, "game": args.game, "section": args.section, "tags": [],
        "sources": [], "related_content": [], "status": "DRAFT",
    }
    path.write_text(A.dump(meta, "Write the post here."))
    print(path)


def cmd_check(args, cfg):
    meta, body, path = A.load_article(args.slug, cfg)
    issues = problems(meta, body)
    meta = ensure_cover(meta, A.covers_dir(cfg))
    path.write_text(A.dump(meta, body))
    for i in issues:
        print(f"FIX   {i}")
    print(f"{'OK' if not issues else 'NOT READY'}  {args.slug} ({meta['status']}); share image drawn")
    sys.exit(1 if issues else 0)


def cmd_publish(args, cfg):
    done, refused = [], []
    for slug in args.slugs:
        meta, body, path = A.load_article(slug, cfg)
        issues = problems(meta, body)
        if issues:
            refused.append(f"{slug}: " + "; ".join(issues))
            continue
        meta["status"] = "PUBLISHED"
        if not meta.get("published_at"):                        # set once, never moved
            meta["published_at"] = meta["updated_at"] = A.iso(A.now_utc())
        meta = ensure_cover(meta, A.covers_dir(cfg))
        path.write_text(A.dump(meta, body))
        done.append(slug)
    for s in done:
        print(f"PUBLISHED locally: {s}")
    for r in refused:
        print(f"NOT PUBLISHED: {r}")
    if done:
        print("Put them online with: bash scripts/deploy_site.sh")
    sys.exit(1 if refused else 0)


def cmd_list(args, cfg):
    for meta, _, _ in A.all_articles(cfg):
        print(f"{meta.get('status', '?'):16} {meta.get('slug')}")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("new")
    n.add_argument("title")
    n.add_argument("--slug")
    n.add_argument("--bucket", choices=BUCKETS, default="EVERGREEN")
    n.add_argument("--game", default="gta-vi")
    n.add_argument("--section", choices=("leonida", "gaming", "tech", "entertainment"), default="leonida")
    sub.add_parser("check").add_argument("slug")
    sub.add_parser("publish").add_argument("slugs", nargs="+")
    sub.add_parser("list")
    args = ap.parse_args()
    cfg = load_config()
    {"new": cmd_new, "check": cmd_check, "publish": cmd_publish, "list": cmd_list}[args.cmd](args, cfg)


if __name__ == "__main__":
    main()
