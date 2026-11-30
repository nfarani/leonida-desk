---
description: One unattended desk run (the cloud routine, three times a day). Researches, writes up to 5 articles, publishes only what the gate approves.
allowed-tools: Bash, Read, Write, Edit, WebFetch, WebSearch
argument-hint: "[morning|afternoon|evening]"
---

Unattended desk run: $ARGUMENTS

You are running without an editor watching. Read CLAUDE.md first; every rule in it applies, in
particular sections 2 (editorial standards), 4 (verification) and 13 (articles, the gate and
**Search quality**). When a rule and this run book disagree, the rule wins and you say so in the report.
Use `python` (or `.venv/bin/python`). No paid APIs: the pipeline runs on feeds and heuristics
(`llm.enabled: false`); you do the editorial judgement and the writing yourself, in this session.

## 1. Set up
```bash
python -m pip install -q -r requirements-desk.txt
bash scripts/db_sync.sh pull          # the research database lives in R2, never in git
[ -f data/gta6_intel.db ] || python scripts/init_db.py
```
If `db_sync.sh pull` fails (no token, no network), stop: a run on an empty database would re-discover
old stories as new. Report the error and end.

## 2. Research
```bash
python scripts/morning.py --count 20
```
Read `outputs/briefings/latest.md`: the hot list, the radar, "Guide leads" and run diagnostics.

## 3. Choose at most 5 pieces of work
Caps are ceilings. Writing nothing is a valid run. In order of preference:

1. **Update an existing article** when a hot story develops one we already cover (a new patch for
   the patch tracker, new facts for a guide). Same slug, real new facts, `updated_at` moves.
2. **A GTA VI guide or reference topic** that has enough evidence: `python scripts/article.py packet
   topic:<id>` for topics in `config/evergreen.yaml` (check `python scripts/desk.py top` for which
   are supported). Guides must add structure, comparison or synthesis across several sources.
3. **A hot-list story** (GTA VI first, then other games), labelled `HIGH_CONFIDENCE_REPORT` or
   `CONFIRMED`, not already covered (`python scripts/article.py list`), with at least two credible
   outlets or an official source. Rumours may be drafted, but they will wait for the editor.

Skip anything that would only paraphrase one outlet, duplicate an article, or chase a keyword.

## 4. Write each piece
Follow `commands/article.md` step by step: packet, open every cited source in this session, claims,
angle, draft, `python scripts/article.py check <slug>`, fix every ERROR. Never weaken a check. If a
piece stays DO_NOT_PUBLISH after one honest fix, leave it as DRAFT and move on.

Useful embeds: when a source in the packet is a YouTube video from Rockstar or a creator showing what
the guide describes, it may be cited and linked. Never embed a video you have not opened.

## 5. Publish what the gate approved
For each article whose status is `APPROVED` with `approved_by: gate`:
```bash
python scripts/publish_article.py <slug>
```
Never publish anything else: `REVIEW_REQUIRED` waits for the editor. Never run `/approve-article`.

## 6. Save and ship
```bash
python -m pytest -q                    # must pass; if it fails, do not push, report it
bash scripts/db_sync.sh push
git add site/src/content/articles site/public/covers data/evidence
git commit -m "Desk run ($ARGUMENTS): <n> published, <n> waiting for review"
git pull --rebase && git push origin HEAD:main   # Cloudflare Workers Builds deploys main
```
Commit only those paths. Never commit `.env`, the database or briefings.

## 7. Report (the routine's final message; the editor reads it)
- Top 10 of the hot list, one line each, with label.
- Published: title, label, URL. Waiting for review: title and the gate's reasons.
- Skipped work and why. Sources that could not be opened. Any rule you could not follow.
