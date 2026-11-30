"""Print the readable text of an article (its <h1> and paragraphs), so a writer reads the page itself
rather than a summary of it. Identifies itself with the desk's own user agent; a site that refuses
it is not read.

    python scripts/read_source.py <url> [--max 12000]
"""
import argparse
import html
import re
import sys

import requests

import _path  # noqa: F401
from research.config import load_config


def readable(page: str) -> str:
    page = re.sub(r"(?is)<(script|style|noscript|svg|nav|footer|header|aside|form)[^>]*>.*?</\1>", " ", page)
    blocks = re.findall(r"(?is)<(h1|h2|h3|p|li)[^>]*>(.*?)</\1>", page)
    out = []
    for tag, inner in blocks:
        text = html.unescape(re.sub(r"(?s)<[^>]+>", "", inner))
        text = re.sub(r"\s+", " ", text).strip()
        if len(text) < 25 and tag in ("p", "li"):
            continue
        out.append(("## " if tag in ("h1", "h2", "h3") else "") + text)
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--max", type=int, default=12000)
    a = ap.parse_args()
    cfg = load_config()
    ua = cfg["settings"]["discovery"]["user_agent"]
    try:
        r = requests.get(a.url, headers={"User-Agent": ua}, timeout=20)
    except requests.RequestException as e:
        sys.exit(f"UNREADABLE: {e}")
    if not r.encoding or r.encoding.lower() == "iso-8859-1":
        r.encoding = "utf-8"
    text = readable(r.text)
    if r.status_code != 200 or len(text) < 400:
        sys.exit(f"UNREADABLE: HTTP {r.status_code}, {len(text)} chars of text at {r.url}")
    print(f"URL: {r.url}\n")
    print(text[: a.max])


if __name__ == "__main__":
    main()
