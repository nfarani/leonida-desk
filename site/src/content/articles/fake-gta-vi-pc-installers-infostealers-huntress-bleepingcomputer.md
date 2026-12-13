---
story_id: 494
parent_event_id: null
angle_id: fake-pc-installers-warning
hero_media:
  src: /covers/fake-gta-vi-pc-installers-infostealers-huntress-bleepingcomputer.png
  alt: 'Fake GTA VI PC installers are spreading infostealers: what researchers found'
  credit: Open World Times
  generated: true
related_content: []
status: REVIEW_REQUIRED
title: 'Fake GTA VI PC installers are spreading infostealers: what researchers found'
slug: fake-gta-vi-pc-installers-infostealers-huntress-bleepingcomputer
description: Researchers at Huntress and BleepingComputer warn that downloads claiming to be GTA VI for PC carry infostealers and backdoors. What they found.
editorial_bucket: BREAKING
verification_status: CREDIBLE_RUMOUR
game: null
content_type: news
tags:
- GTA VI
- Security
- Malware
- PC
article_id: fake-gta-vi-pc-installers-infostealers-huntress-bleepingcomputer
author: Open World Times
evidence_packet: story-494
section: gaming
created_at: '2026-12-13T07:05:14+00:00'
published_at: null
updated_at: '2026-12-13T07:05:32+00:00'
content_hash: 18f92b16c5a4f21f
sources:
- name: tech.yahoo.com
  url: https://tech.yahoo.com/cybersecurity/articles/fake-gta-vi-pc-installers-140000048.html
  title: 'TechRadar (via Yahoo): Fake GTA VI PC installers seen distributing infostealers and backdoors'
  published_at: '2026-12-12'
- name: bleepingcomputer.com
  url: https://www.bleepingcomputer.com/news/security/grand-theft-access-how-gta-vi-became-a-lure-in-a-cybercrime-ecosystem/
  title: 'BleepingComputer: Grand Theft Access: How GTA VI Became a Lure in a Cybercrime Ecosystem'
  published_at: null
originality_score: 46
quality_score: 100
gate: REVIEW_REQUIRED
gate_reasons:
- credible rumour always needs an editor
- originality 46 is below 70
- needs 2 independent credible sources or a primary source (has 0 credible, 0 primary)
---

Anything claiming to be a working PC version of *GTA VI* is almost certainly an infostealer or a backdoor, security firm Huntress warns, according to TechRadar.[^c2] Rockstar released the game on November 19 for PlayStation and Xbox, but not PC.[^c3]

## What Huntress found

Huntress's report on a new wave of malware after the release found alleged downloads on piracy sites, ordinary websites and YouTube. GitHub is a particularly attractive host because it is a trusted domain.[^c4]

The researchers observed ClickFix lures, DLL sideloading, and a RuntimeBroker.exe file that installs the REVSTEALER infostealer, which targets browser logins, cookies, crypto wallets and gaming sessions.[^c5] In one ClickFix attack, a page told victims to temporarily pause Microsoft Defender's real-time protection and paste a PowerShell command.[^c6]

## The demand behind it

Huntress says a community project called Leonida, aimed at getting the game running on Windows, drew more than 180,000 Discord members before Take-Two issued a DMCA notice affecting roughly 3,000 GitHub forks. That interest blurs the line between legitimate efforts and malware.[^c7]

## BleepingComputer's separate findings

BleepingComputer's analysts say that by December 1 the game was already a widely exploited cybercrime lure, and a 10-minute search surfaced 36 unique malicious or highly suspicious domains.[^c8] One fake installer, branded LEONIDA.SYS, delivers a 192 MB ZIP that had zero detections on VirusTotal and downloads further malware.[^c9] The same research found fake cloud gaming sites, cryptocurrency presale scams and fake storefronts, including a fake cloud platform whose Android app harvests credit card details.[^c10]

It adds that one fake installer can hand an attacker an employee's saved work passwords and Microsoft 365 session cookies.[^c11]

## How the scams changed

Before launch, most scams revolved around ISO files with fake installers, promoted through SEO poisoning. After release, Huntress says, attacks diversified into ClickFix lures, DLL sideloading and more.[^c12] BleepingComputer, looking at the same fortnight from the domain side, found a wider spread still: fake installers, fake cloud gaming and fake storefronts.[^c8][^c10]

| | Huntress (via TechRadar) | BleepingComputer |
|---|---|---|
| Main vector | GitHub repositories, ClickFix, DLL sideloading[^c4][^c5] | Fake installer sites, cloud gaming and crypto scams[^c9][^c10] |
| Payload named | REVSTEALER infostealer[^c5] | Further malware downloaded after a fake install[^c9] |

## What to do

Both reports point the same way: there is no official PC release to download. Treat any "GTA VI PC" installer as malware.[^c2]

<!-- citations:start -->
[^c2]: [tech.yahoo.com: TechRadar (via Yahoo): Fake GTA VI PC installers seen distributing infostealers and backdoors](https://tech.yahoo.com/cybersecurity/articles/fake-gta-vi-pc-installers-140000048.html), 2026-12-12.
[^c3]: [tech.yahoo.com: TechRadar (via Yahoo): Fake GTA VI PC installers seen distributing infostealers and backdoors](https://tech.yahoo.com/cybersecurity/articles/fake-gta-vi-pc-installers-140000048.html), 2026-12-12.
[^c4]: [tech.yahoo.com: TechRadar (via Yahoo): Fake GTA VI PC installers seen distributing infostealers and backdoors](https://tech.yahoo.com/cybersecurity/articles/fake-gta-vi-pc-installers-140000048.html), 2026-12-12.
[^c5]: [tech.yahoo.com: TechRadar (via Yahoo): Fake GTA VI PC installers seen distributing infostealers and backdoors](https://tech.yahoo.com/cybersecurity/articles/fake-gta-vi-pc-installers-140000048.html), 2026-12-12.
[^c6]: [tech.yahoo.com: TechRadar (via Yahoo): Fake GTA VI PC installers seen distributing infostealers and backdoors](https://tech.yahoo.com/cybersecurity/articles/fake-gta-vi-pc-installers-140000048.html), 2026-12-12.
[^c7]: [tech.yahoo.com: TechRadar (via Yahoo): Fake GTA VI PC installers seen distributing infostealers and backdoors](https://tech.yahoo.com/cybersecurity/articles/fake-gta-vi-pc-installers-140000048.html), 2026-12-12.
[^c8]: [bleepingcomputer.com: BleepingComputer: Grand Theft Access: How GTA VI Became a Lure in a Cybercrime Ecosystem](https://www.bleepingcomputer.com/news/security/grand-theft-access-how-gta-vi-became-a-lure-in-a-cybercrime-ecosystem/), date not shown.
[^c9]: [bleepingcomputer.com: BleepingComputer: Grand Theft Access: How GTA VI Became a Lure in a Cybercrime Ecosystem](https://www.bleepingcomputer.com/news/security/grand-theft-access-how-gta-vi-became-a-lure-in-a-cybercrime-ecosystem/), date not shown.
[^c10]: [bleepingcomputer.com: BleepingComputer: Grand Theft Access: How GTA VI Became a Lure in a Cybercrime Ecosystem](https://www.bleepingcomputer.com/news/security/grand-theft-access-how-gta-vi-became-a-lure-in-a-cybercrime-ecosystem/), date not shown.
[^c11]: [bleepingcomputer.com: BleepingComputer: Grand Theft Access: How GTA VI Became a Lure in a Cybercrime Ecosystem](https://www.bleepingcomputer.com/news/security/grand-theft-access-how-gta-vi-became-a-lure-in-a-cybercrime-ecosystem/), date not shown.
[^c12]: [tech.yahoo.com: TechRadar (via Yahoo): Fake GTA VI PC installers seen distributing infostealers and backdoors](https://tech.yahoo.com/cybersecurity/articles/fake-gta-vi-pc-installers-140000048.html), 2026-12-12.
<!-- citations:end -->
