---
story_id: 582
parent_event_id: null
angle_id: basecamp-hey-37signals-breach-76000-accounts
title: 37signals discloses breach affecting about 76,000 Basecamp and HEY accounts
slug: basecamp-hey-37signals-breach-76000-accounts
description: A key mistakenly published in public code let someone read account details. 37signals says passwords and full card numbers were not taken.
hero_media:
  src: /covers/basecamp-hey-37signals-breach-76000-accounts.png
  alt: 37signals discloses breach affecting about 76,000 Basecamp and HEY accounts
  credit: Open World Times
  generated: true
author: Open World Times
editorial_bucket: BREAKING
verification_status: CREDIBLE_RUMOUR
content_type: news
tags:
- 37signals
- Basecamp
- HEY
- Data breach
related_content: []
status: REVIEW_REQUIRED
evidence_packet: story-582
section: tech
article_id: basecamp-hey-37signals-breach-76000-accounts
created_at: '2026-12-31T07:09:02+00:00'
published_at: null
updated_at: '2026-12-31T07:09:02+00:00'
content_hash: e8fbf411c9f8ffb8
sources:
- name: 9to5Mac
  url: https://9to5mac.com/2026/12/30/basecamp-and-hey-maker-discloses-data-breach-affecting-76000-accounts
  title: Basecamp and HEY maker discloses data breach affecting 76,000 accounts
  published_at: '2026-12-31T01:04:52+00:00'
- name: kbytechnologies.com
  url: https://www.kbytechnologies.com/news-security/37signals-key-in-public-code-exposed-76000-basecamp-hey-accounts
  title: 'KBY: 37signals Breach: 76,000 Basecamp and HEY Accounts Exposed'
  published_at: '2026-12-31'
originality_score: 54
quality_score: 100
gate: REVIEW_REQUIRED
gate_reasons:
- credible rumour always needs an editor
- originality 54 is below 70
- needs 2 independent credible sources or a primary source (has 1 credible, 0 primary)
---

37signals, the company behind Basecamp and HEY, has confirmed that someone accessed details from about 76,000 accounts using an internal key it mistakenly published in public code.[^c2] The affected accounts span Basecamp, HEY, Fizzy and the company's older products.[^c3]

## What was accessed

For every affected account, the owner's name and email address, the account's name and plan, and the date it was opened were accessed.[^c5] For some accounts the data also covered invoice dates and amounts, when the account was last used and how much storage it held, the card's brand, last four digits and expiration date, an extra invoice email address with any notes, and a short internal note. 37signals says the card details are not enough to charge a card.[^c6]

The company says passwords, full card numbers and anything customers keep in its products were not accessed, and that it has found no changes to customer accounts.[^c7]

## How long the key was exposed

According to 37signals, the key had been public for over a year. Its logs go back only about a month and show no outside use before December 30, but the company says it cannot rule out earlier access.[^c4] KBY reports the key was used on Wednesday, December 30, and that 37signals shut it off the same day.[^c9]

## What affected customers should do

Owners of affected accounts are being contacted by email, although 37signals may be unable to reach former HEY users whose accounts are closed. Anyone can email privacy@37signals.com to ask for more information about their account, and the company tells users to watch for phishing emails that might use the exposed details.[^c8]

## What we don't know

It is not known whether the earlier, unlogged period saw any use, or how many of the 76,000 accounts had billing details exposed.[^c10] We could not open 37signals' own notice, so this report relies on 9to5Mac and KBY, which both cite it.

<!-- citations:start -->
[^c2]: [9to5Mac: Basecamp and HEY maker discloses data breach affecting 76,000 accounts](https://9to5mac.com/2026/12/30/basecamp-and-hey-maker-discloses-data-breach-affecting-76000-accounts), 2026-12-31.
[^c3]: [9to5Mac: Basecamp and HEY maker discloses data breach affecting 76,000 accounts](https://9to5mac.com/2026/12/30/basecamp-and-hey-maker-discloses-data-breach-affecting-76000-accounts), 2026-12-31.
[^c5]: [9to5Mac: Basecamp and HEY maker discloses data breach affecting 76,000 accounts](https://9to5mac.com/2026/12/30/basecamp-and-hey-maker-discloses-data-breach-affecting-76000-accounts), 2026-12-31.
[^c6]: [9to5Mac: Basecamp and HEY maker discloses data breach affecting 76,000 accounts](https://9to5mac.com/2026/12/30/basecamp-and-hey-maker-discloses-data-breach-affecting-76000-accounts), 2026-12-31.
[^c7]: [9to5Mac: Basecamp and HEY maker discloses data breach affecting 76,000 accounts](https://9to5mac.com/2026/12/30/basecamp-and-hey-maker-discloses-data-breach-affecting-76000-accounts), 2026-12-31.
[^c4]: [9to5Mac: Basecamp and HEY maker discloses data breach affecting 76,000 accounts](https://9to5mac.com/2026/12/30/basecamp-and-hey-maker-discloses-data-breach-affecting-76000-accounts), 2026-12-31.
[^c9]: [kbytechnologies.com: KBY: 37signals Breach: 76,000 Basecamp and HEY Accounts Exposed](https://www.kbytechnologies.com/news-security/37signals-key-in-public-code-exposed-76000-basecamp-hey-accounts), 2026-12-31.
[^c8]: [9to5Mac: Basecamp and HEY maker discloses data breach affecting 76,000 accounts](https://9to5mac.com/2026/12/30/basecamp-and-hey-maker-discloses-data-breach-affecting-76000-accounts), 2026-12-31.
[^c10]: [kbytechnologies.com: KBY: 37signals Breach: 76,000 Basecamp and HEY Accounts Exposed](https://www.kbytechnologies.com/news-security/37signals-key-in-public-code-exposed-76000-basecamp-hey-accounts), 2026-12-31.
<!-- citations:end -->
