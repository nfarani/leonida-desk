---
description: Publish one or more articles the editor has approved (Leonida Desk or news), and put them online.
allowed-tools: Bash, Read
argument-hint: <slug> [<slug> ...] | all-drafts-from-today
---

The editor has approved `$ARGUMENTS`. Use `.venv/bin/python` if `python` is not on PATH.

1. `python scripts/post.py publish <slugs>` (refuses a post with missing front matter). If the editor
   says "all" for a batch, list the batch's slugs first and publish exactly those, never older drafts.
2. `bash scripts/deploy_site.sh` once for the whole batch, to build and deploy the production site. Deploy only because the
   editor asked by running this command; never deploy a preview build.
3. Ask before committing or pushing: pushes to `main` also deploy through Cloudflare Workers Builds.
4. Report the live URL: `<publication.site_url>/articles/<slug>/` from `config/publishing.yaml`.
