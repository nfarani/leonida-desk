---
description: Write a blog post from what the editor sends (notes, links, finds). Ends as a draft.
allowed-tools: Bash, Read, Write, Edit, WebFetch
argument-hint: <topic, notes or links>
---

Write one Leonida Desk story from: $ARGUMENTS

The Leonida Desk is Open World Times' in-universe GTA VI section (CLAUDE.md section 1): where to find things, easter eggs,
secrets, wildlife, news worth knowing. The editor brings the material; you turn it into a good post.
Use `.venv/bin/python` if `python` is not on PATH.

1. **Read the material.** The editor's notes are the main source. Open any link they send
   (WebFetch or `python scripts/read_source.py <url>`). If a page will not open, say so.
2. **Don't fill gaps from memory.** Locations, names, mission details, animals and numbers come from
   the editor's material, not from what you think you know about the game. If something the post
   needs is missing, ask the editor or leave it out. Say "reportedly" or "players say" when that is
   what the material supports. Rumours and leaks are never written as fact.
3. **Credit finds.** If a post is built on someone else's discovery (a Reddit post, a video, an
   article), credit and link them, and add them under `sources`. Write our own post; never copy theirs.
4. **Scaffold:** `python scripts/post.py new "<title>" --bucket EVERGREEN|DISCOVERY|BREAKING|EXPLAINER`
   (EVERGREEN = guides and where-to-find, DISCOVERY = easter eggs and secrets, BREAKING = news).
   Fill `description` (one line), `tags`, `sources` (name + url, only links you actually opened or the
   editor gave you). Leave `verification_status` empty for guides and finds; set it only for news or
   rumours (`CREDIBLE_RUMOUR`, `THEORY`, ...).
5. **Write it in the house voice and format: read `docs/style-guide.md` first.** Leonida's weary local
   reporter, news-story form, funny and informative at once, American English, PG-13. Title = searchable topic + joke. Every game
   detail is real; only the reporter's reactions and fictional residents' quotes are invented.
   Research it from at least two written sources (reels are only topic ideas), keep it to about
   250-350 words and end with the sources line. If nobody would search for the topic, say so.
6. **Check:** `python scripts/post.py check <slug>` and fix anything it lists.
7. **Report** the slug, a two-line summary, anything you were unsure about or left out, and how to
   preview it (`cd site && npm run preview:drafts`). It stays a DRAFT until the editor runs `/publish`.
