---
description: The daily news run (cloud routine, every morning). Researches gaming, tech, entertainment and GTA VI news and drafts about 5 articles for the editor. Publishes nothing.
allowed-tools: Bash, Read, Write, Edit, WebFetch, WebSearch
---

Daily news run for Open World Times.

You are running without the editor watching. Read CLAUDE.md first; every rule applies, in particular
sections 1 (the two sides of the site), 2 (editorial standards), 4 (verification) and 13 (articles and
**Search quality**). When a rule and this run book disagree, the rule wins and you say so in the report.
Use `python` (or `.venv/bin/python`). No paid APIs: you do the judging and writing in this session.
**You never publish.** Every article ends as DRAFT or REVIEW_REQUIRED; the editor approves with `/publish`.

## 1. Set up
```bash
python -m pip install -q -r requirements-desk.txt
python scripts/init_db.py             # a fresh research database every run
python scripts/article.py list        # what we have already written: never cover these again
```
The research database is not kept between runs (operator decision, 10 Dec 2026: R2 storage is not
enabled on the account). Discovery only looks at the last 7 days, and duplicates are caught by checking
every candidate against the articles already in `site/src/content/articles/` (titles and topics, not
just slugs). If a story is clearly one we already covered, update that article or skip it.

## 2. Research
```bash
python scripts/morning.py --count 20
```
Read `outputs/briefings/latest.md`: the hot list, the tech list, the entertainment list and the radar.

## 3. Choose about 5 stories
Five is a ceiling, not a quota; fewer good ones beat five thin ones. Aim for a mix across:
- **Gaming** (including GTA VI *news*: sales, updates, Rockstar; not Leonida Desk material, which the
  editor researches from reels),
- **Tech** (the tech list),
- **Entertainment** (the entertainment list): film, TV and music. Prefer game-related stories (🎮:
  adaptations, soundtracks, gaming culture); when there are none worth writing, take general film, TV or
  music news. No celebrity gossip.
Pick stories that are fresh, carried by at least two credible outlets or an official source, and not
already covered (`python scripts/article.py list`). Update an existing article instead of writing a
new one when a story we cover develops.

## 4. Write each one
Follow `commands/article.md` step by step: packet, open every cited source, claims, angle, draft,
`python scripts/article.py check <slug>`, fix every ERROR. Never weaken a check.
- Style: straight, factual news (IGN/Eurogamer register), byline `Open World Times`. Not the Leonida
  Desk voice.
- Front matter `section`: `gaming`, `tech` or `entertainment`.
- **Picture** (CLAUDE.md, "Blog images"): a fitting Rockstar screenshot from `assets/rockstar/` if
  present, else an official Steam store screenshot of the game (Steam's `appdetails` API; credit
  "Image: <publisher> (official Steam screenshot)"), else a free Wikimedia Commons photo with its
  author and license in the credit. Resize to 1600px into `site/public/images/<slug>.jpg`. If nothing
  fits, leave it: the newspaper clipping is drawn automatically. Never use another outlet's images.

## 5. Save and ship the drafts
```bash
python -m pytest -q                    # must pass; if it fails, do not push, report it
git add site/src/content/articles site/public/covers site/public/images data/evidence
git commit -m "News run: <n> drafts for review"
git pull --rebase && git push origin HEAD:main
```
Drafts are not built into the live site, so pushing them publishes nothing.

## 6. Report (the routine's final message; the editor reads it)
For each draft: section, title, label, one-line summary, slug, and anything the editor should check.
End with the line the editor can send back: `/publish <slug> <slug> ...`.
Then: stories skipped and why, sources that could not be opened, any rule you could not follow.
