---
story_id: 543
parent_event_id: null
angle_id: gemini-helium-what-changes
hero_media:
  src: /covers/gemini-helium-google-model-replaces-hydrogen.png
  alt: Google launches Gemini Helium, replacing Hydrogen a month after its debut
  credit: Open World Times
  generated: true
related_content: []
status: REVIEW_REQUIRED
title: Google launches Gemini Helium, replacing Hydrogen a month after its debut
slug: gemini-helium-google-model-replaces-hydrogen
description: Google's new Gemini Helium model is built for speed and cost. What Google claims, where it is available, what it costs and what has not been independently tested.
editorial_bucket: BREAKING
verification_status: CREDIBLE_RUMOUR
game: null
content_type: news
tags:
- Google
- Gemini
- AI models
author: Open World Times
evidence_packet: story-543
section: tech
article_id: gemini-helium-google-model-replaces-hydrogen
created_at: '2026-12-19T07:09:13+00:00'
published_at: null
updated_at: '2026-12-19T07:09:33+00:00'
content_hash: 5decff27bc61bfc8
sources:
- name: 9to5Mac
  url: https://9to5google.com/2026/12/18/gemini-helium
  title: Google announces ‘Gemini Helium’ to replace one-month-old Hydrogen
  published_at: '2026-12-18T16:10:54+00:00'
- name: blog.google
  url: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/
  title: 'Google: Gemini Helium: fast AI for high-volume workloads'
  published_at: null
originality_score: 45
quality_score: 100
gate: REVIEW_REQUIRED
gate_reasons:
- credible rumour always needs an editor
- originality 45 is below 70
- needs 2 independent credible sources or a primary source (has 1 credible, 0 primary)
---

Google announced Gemini Helium on December 18, a faster and cheaper model that replaces Gemini Hydrogen, which launched a little over a month earlier.[^c3] Google says it is built for high-volume workloads, parallel subagents and everyday tasks.[^c3]

## What Google claims

At its default thinking setting, Helium matches Hydrogen's top intelligence score while using over 40% fewer output tokens, Google says.[^c4] In Google's internal live coding tests it lowers estimated costs by 20% to 30% at medium thinking and completes coding turns up to two times faster at xhigh.[^c5] On the Artificial Analysis Intelligence Index v5.1 it scores 55 at xhigh thinking, up from 50 for Hydrogen.[^c6]

These figures come from Google and the benchmark providers it cites, including internal evaluations.[^c12] We have not seen independent testing.

## Helium against Hydrogen, in Google's numbers

| Measure | Hydrogen | Helium |
|---|---|---|
| Artificial Analysis Intelligence Index v5.1 (xhigh) | 50 | 55[^c6] |
| Zapier AutomationBench v1.5 | 44% | 52%[^c15] |
| HLE-Diamond (xhigh) | 58.8% | 64.7%[^c15] |
| GraphWalks, 256k to 1M tokens | 58.5% | 86.8%[^c15] |
| Arena Agent Arena Index (xhigh) | 1,265 | 1,284[^c14] |
| Price per million tokens (input / output) | $1.50 / $7.50 | $1.50 / $7.50[^c13] |

The price per token is unchanged, so any savings come from using fewer tokens and finishing tasks sooner.[^c13][^c4] On the Agent Arena Index Google says Helium finished tasks in 43% less median time at a 17% lower median cost per task.[^c14]

## Price and availability

Helium costs $1.50 per million input tokens and $7.50 per million output tokens, with a 1 million-token context window.[^c7] It is rolling out in the Gemini API, Google AI Studio, Google Antigravity, Gemini for business and the Gemini app, and for Google AI Pro and Ultra subscribers in AI Mode in Search; it is also the default model for the new Gemini agent.[^c8]

In the Gemini app, AI Pro and AI Ultra subscribers get it directly, while free users can reach it through Auto model selection.[^c9]

## Developer changes

Google is reintroducing a minimal thinking level in the API for latency-sensitive routing and high-volume workloads.[^c11] 9to5Google reports Google is also dropping the "4" generation number before "Helium" as part of a simpler naming scheme for all current models.[^c10]

<!-- citations:start -->
[^c3]: [blog.google: Google: Gemini Helium: fast AI for high-volume workloads](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/), date not shown.
[^c4]: [blog.google: Google: Gemini Helium: fast AI for high-volume workloads](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/), date not shown.
[^c5]: [blog.google: Google: Gemini Helium: fast AI for high-volume workloads](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/), date not shown.
[^c6]: [blog.google: Google: Gemini Helium: fast AI for high-volume workloads](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/), date not shown.
[^c12]: [blog.google: Google: Gemini Helium: fast AI for high-volume workloads](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/), date not shown.
[^c15]: [blog.google: Google: Gemini Helium: fast AI for high-volume workloads](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/), date not shown.
[^c14]: [blog.google: Google: Gemini Helium: fast AI for high-volume workloads](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/), date not shown.
[^c13]: [9to5Mac: Google announces ‘Gemini Helium’ to replace one-month-old Hydrogen](https://9to5google.com/2026/12/18/gemini-helium), 2026-12-18.
[^c7]: [blog.google: Google: Gemini Helium: fast AI for high-volume workloads](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/), date not shown.
[^c8]: [blog.google: Google: Gemini Helium: fast AI for high-volume workloads](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/), date not shown.
[^c9]: [9to5Mac: Google announces ‘Gemini Helium’ to replace one-month-old Hydrogen](https://9to5google.com/2026/12/18/gemini-helium), 2026-12-18.
[^c11]: [blog.google: Google: Gemini Helium: fast AI for high-volume workloads](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/), date not shown.
[^c10]: [9to5Mac: Google announces ‘Gemini Helium’ to replace one-month-old Hydrogen](https://9to5google.com/2026/12/18/gemini-helium), 2026-12-18.
<!-- citations:end -->
