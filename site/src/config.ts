// Publication identity. Keep in step with config/publishing.yaml -> publication.
export const SITE = {
  name: 'Open World Times',
  tagline: 'Gaming, tech and entertainment news, plus dispatches from inside the games.',
  description:
    'Open World Times covers gaming, tech and game-related entertainment news, with sources shown, and runs The Leonida Desk: in-universe reporting from GTA VI with the game details kept real.',
  byline: 'Open World Times',
  locale: 'en-US',
};

// The site's sections (operator decision, 10 Dec 2026). `leonida` is The Leonida Desk: in-universe GTA VI
// reporting by a fictional reporter. The others are straight, sourced news.
export const SECTIONS = {
  leonida: { label: 'The Leonida Desk', path: '/leonida-desk/', blurb: 'Dispatches from inside GTA VI by our (fictional) man in Leonida, Walt Hargrove. The jokes are his; the game details are real.' },
  gaming: { label: 'Gaming', path: '/gaming/', blurb: 'Gaming news, with the sources shown and every claim labelled by how well it is sourced.' },
  tech: { label: 'Tech', path: '/tech/', blurb: 'Gadgets, hardware and software news, held to the same sourcing and labels.' },
  entertainment: { label: 'Entertainment', path: '/entertainment/', blurb: 'Film, TV and music news, starting with the stories that touch games: adaptations, soundtracks and gaming culture.' },
} as const;
export type Section = keyof typeof SECTIONS;

/** The editor (operator decision, 11 Dec 2026). A pen name for the real human editor, who chooses and
 *  approves every article. Say only things about the editor that are true; never invent credentials. */
export const EDITOR = { name: 'M.K. Rowe', url: '/about/#editor' };

/** The Leonida Desk's reporter. Fictional, and always presented as such. */
export const DESK = { name: 'The Leonida Desk', reporter: 'Walt Hargrove' };

export const BUCKETS = {
  BREAKING: { label: 'News', path: '/news/', blurb: 'New developments, labelled by how well they are sourced.' },
  DISCOVERY: { label: 'Discoveries', path: '/discoveries/', blurb: 'Details found in official material. What is observed, and what is interpretation.' },
  EXPLAINER: { label: 'Explainers', path: '/explainers/', blurb: 'What a development means, how it compares, and what is still unknown.' },
  EVERGREEN: { label: 'Guides', path: '/guides/', blurb: 'Reference pieces that stay useful: what is on the record, kept up to date.' },
} as const;

export type Bucket = keyof typeof BUCKETS;

export const LABELS: Record<string, { text: string; tone: string; meaning: string }> = {
  CONFIRMED: { text: 'Confirmed', tone: 'confirmed', meaning: 'Stated by the developer, publisher or platform holder in an official channel.' },
  HIGH_CONFIDENCE_REPORT: { text: 'High-confidence report', tone: 'report', meaning: 'Reported by a top-tier outlet. Not an official statement.' },
  CREDIBLE_RUMOUR: { text: 'Credible rumour', tone: 'rumour', meaning: 'Unconfirmed, but carried by credible journalism.' },
  COMMUNITY_DISCOVERY: { text: 'Community discovery', tone: 'discovery', meaning: 'An observable find in official material. The interpretation is unverified.' },
  THEORY: { text: 'Theory', tone: 'theory', meaning: 'A reasoned interpretation by the community. Not fact.' },
  SPECULATION: { text: 'Speculation', tone: 'speculation', meaning: 'Unsourced or weakly sourced.' },
  FALSE_OR_DEBUNKED: { text: 'False / debunked', tone: 'debunked', meaning: 'Officially denied or credibly disproven.' },
};
