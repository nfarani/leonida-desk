---
story_id: 615
parent_event_id: null
angle_id: discord-phoenix-early-access
hero_media:
  src: /covers/discord-phoenix-rust-client-early-access.png
  alt: Discord starts early access for Phoenix, its Rust rebuild without Electron
  credit: Open World Times
  generated: true
related_content: []
status: REVIEW_REQUIRED
title: Discord starts early access for Phoenix, its Rust rebuild without Electron
slug: discord-phoenix-rust-client-early-access
description: Nitro subscribers can now try Discord's rebuilt app. What it replaces, who gets it, and what remains unproven.
editorial_bucket: BREAKING
verification_status: CREDIBLE_RUMOUR
game: null
content_type: news
tags:
- Discord
- Rust
- Electron
author: Open World Times
evidence_packet: story-615
section: tech
article_id: discord-phoenix-rust-client-early-access
created_at: '2026-12-12T07:05:58+00:00'
published_at: null
updated_at: '2026-12-12T07:06:09+00:00'
content_hash: 34700f889053a8aa
sources:
- name: Ars Technica (gadgets)
  url: https://arstechnica.com/gadgets/2026/12/discord-is-ditching-electron-for-a-new-rust-based-client
  title: Discord is ditching Electron for a new Rust-based client
  published_at: '2026-12-11T22:24:07+00:00'
- name: macrumors.com
  url: https://macrumors.com/2026/12/10/discord-rebuilt-app
  title: Discord Rolling Out Rebuilt App With Faster Performance
  published_at: null
- name: notebookcheck.net
  url: https://www.notebookcheck.net/Discord-s-Rust-rewrite-Phoenix-is-already-in-its-Android-alpha-and-we-got-it-running-on-retail-phones.1456836.0.html
  title: Discord's Rust rewrite Phoenix is already in its Android alpha
  published_at: null
originality_score: 50
quality_score: 100
gate: REVIEW_REQUIRED
gate_reasons:
- credible rumour always needs an editor
- originality 50 is below 70
- needs 2 independent credible sources or a primary source (has 1 credible, 0 primary)
---

Discord has begun a gradual early-access rollout of Phoenix, its rebuilt app written in Rust, to Nitro subscribers, Ars Technica reports. The company promises faster startup, better parity across operating systems and lower RAM and CPU usage.[^c2]

## Who gets it, and how

MacRumors says Discord announced the early-access launch on 10 December, with Phoenix becoming available to Nitro subscribers over the next few days. It is enabled under Settings > Phoenix, and Discord is asking for feedback and bug reports ahead of a wider release.[^c9][^c10]

According to Ars Technica, Phoenix is available to Nitro members on Windows, macOS, iOS, Android and Linux. Nitro Basic subscribers are not included for now, though Discord says it will also roll the client out to a small percentage of non-Nitro users through its usual A/B testing.[^c3] Testers can switch back and forth between the old and new clients without affecting their settings or messages.[^c4]

Discord says Phoenix will eventually replace the current app as a free update on desktop and mobile. It has not given a date for general availability.[^c4]

## What changes under the hood

Phoenix replaces Electron on PC and React Native on mobile. It uses a shared Rust core and keeps native mobile interfaces. On desktop it uses GPUI, a Rust UI framework from the creators of the Zed code editor, so Discord no longer has to embed a Chromium engine.[^c5]

## How it got here

Discord's use of Rust is not new. Ars Technica points to a 2020 blog post describing the advantages of Rust over Go for the Read States service, where Go's garbage collector periodically scanned the whole cache and caused latency and CPU spikes.[^c11] Notebookcheck says Discord announced a mobile account switcher for its new Rust client on 10 November, and that Android alpha builds already package Phoenix alongside the React Native app, though Phoenix is normally restricted to staff accounts.[^c12][^c13] In its testing the Phoenix interface looks identical to the current app, which suggests Discord is replacing the engine without redesigning the interface.[^c12]

## What remains to be seen

Ars Technica notes that GPUI is still relatively immature. The project's GitHub says it is pre-1.0 and that releases can include breaking API changes. Accessibility is another open question: Zed's own documentation still lists its accessible mode as experimental and incomplete.[^c6]

The performance claims are so far Discord's own. Ars Technica cites Notebookcheck as measuring a 28 percent drop in memory use on a Xiaomi 17 with the Android version of Phoenix against the current release.[^c7] Discord has acknowledged memory problems before: in December 2025 it tested a restart-on-excessive-memory-usage experiment, treating under 1GB of RAM as normal and restarting the Windows app for users above 4GB.[^c8]

<!-- citations:start -->
[^c2]: [Ars Technica (gadgets): Discord is ditching Electron for a new Rust-based client](https://arstechnica.com/gadgets/2026/12/discord-is-ditching-electron-for-a-new-rust-based-client), 2026-12-11.
[^c9]: [macrumors.com: Discord Rolling Out Rebuilt App With Faster Performance](https://macrumors.com/2026/12/10/discord-rebuilt-app), date not shown.
[^c10]: [macrumors.com: Discord Rolling Out Rebuilt App With Faster Performance](https://macrumors.com/2026/12/10/discord-rebuilt-app), date not shown.
[^c3]: [Ars Technica (gadgets): Discord is ditching Electron for a new Rust-based client](https://arstechnica.com/gadgets/2026/12/discord-is-ditching-electron-for-a-new-rust-based-client), 2026-12-11.
[^c4]: [Ars Technica (gadgets): Discord is ditching Electron for a new Rust-based client](https://arstechnica.com/gadgets/2026/12/discord-is-ditching-electron-for-a-new-rust-based-client), 2026-12-11.
[^c5]: [Ars Technica (gadgets): Discord is ditching Electron for a new Rust-based client](https://arstechnica.com/gadgets/2026/12/discord-is-ditching-electron-for-a-new-rust-based-client), 2026-12-11.
[^c11]: [Ars Technica (gadgets): Discord is ditching Electron for a new Rust-based client](https://arstechnica.com/gadgets/2026/12/discord-is-ditching-electron-for-a-new-rust-based-client), 2026-12-11.
[^c12]: [notebookcheck.net: Discord's Rust rewrite Phoenix is already in its Android alpha](https://www.notebookcheck.net/Discord-s-Rust-rewrite-Phoenix-is-already-in-its-Android-alpha-and-we-got-it-running-on-retail-phones.1456836.0.html), date not shown.
[^c13]: [notebookcheck.net: Discord's Rust rewrite Phoenix is already in its Android alpha](https://www.notebookcheck.net/Discord-s-Rust-rewrite-Phoenix-is-already-in-its-Android-alpha-and-we-got-it-running-on-retail-phones.1456836.0.html), date not shown.
[^c6]: [Ars Technica (gadgets): Discord is ditching Electron for a new Rust-based client](https://arstechnica.com/gadgets/2026/12/discord-is-ditching-electron-for-a-new-rust-based-client), 2026-12-11.
[^c7]: [Ars Technica (gadgets): Discord is ditching Electron for a new Rust-based client](https://arstechnica.com/gadgets/2026/12/discord-is-ditching-electron-for-a-new-rust-based-client), 2026-12-11.
[^c8]: [Ars Technica (gadgets): Discord is ditching Electron for a new Rust-based client](https://arstechnica.com/gadgets/2026/12/discord-is-ditching-electron-for-a-new-rust-based-client), 2026-12-11.
<!-- citations:end -->
