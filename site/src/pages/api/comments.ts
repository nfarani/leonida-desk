import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';
import { cfEnv, clean, ipHash, LIMITS } from '../../lib/comments';

export const prerender = false;

const json = (data: unknown, status = 200, cache = 'no-store') =>
  new Response(JSON.stringify(data), { status, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': cache } });

async function published(slug: string): Promise<boolean> {
  if (!/^[a-z0-9-]{1,120}$/.test(slug)) return false;
  const found = await getCollection('articles', (a) => a.data.slug === slug && a.data.status === 'PUBLISHED');
  return found.length > 0;
}

/** Approved comments for one article, oldest first. */
export const GET: APIRoute = async ({ url }) => {
  const slug = url.searchParams.get('slug') ?? '';
  if (!(await published(slug))) return json({ comments: [] }, 404);
  const { results } = await cfEnv.COMMENTS
    .prepare("SELECT id, name, body, created_at FROM comments WHERE slug = ? AND status = 'approved' ORDER BY created_at ASC LIMIT 500")
    .bind(slug).all();
  return json({ comments: results }, 200, 'public, max-age=30');
};

/** A new comment. It is stored as pending and shown only after the editor approves it. */
export const POST: APIRoute = async ({ request }) => {
  let data: Record<string, unknown>;
  try { data = await request.json(); } catch { return json({ error: 'Bad request.' }, 400); }
  // Bots fill the hidden field or submit instantly. Pretend it worked so they learn nothing.
  const started = Number(data.started);
  if (data.website || !started || Date.now() - started < LIMITS.minSecondsOnPage * 1000) return json({ ok: true, pending: true });

  const slug = String(data.slug ?? '');
  const name = clean(data.name, LIMITS.name);
  const body = clean(data.body, LIMITS.body);
  if (!(await published(slug))) return json({ error: 'That article does not exist.' }, 404);
  if (name.length < 1) return json({ error: 'Please add a name.' }, 400);
  if (body.length < 2) return json({ error: 'The comment is empty.' }, 400);
  if ((body.match(/https?:\/\//gi) ?? []).length > LIMITS.maxLinks) return json({ error: `Please include at most ${LIMITS.maxLinks} links.` }, 400);

  const ip = await ipHash(request);
  const recent = await cfEnv.COMMENTS
    .prepare("SELECT COUNT(*) AS n FROM comments WHERE ip_hash = ? AND created_at > strftime('%Y-%m-%dT%H:%M:%SZ', 'now', '-10 minutes')")
    .bind(ip).first<{ n: number }>();
  if ((recent?.n ?? 0) >= LIMITS.perIpPer10Min) return json({ error: 'Too many comments in a short time. Try again in a few minutes.' }, 429);

  await cfEnv.COMMENTS.prepare('INSERT INTO comments (slug, name, body, ip_hash) VALUES (?, ?, ?, ?)').bind(slug, name, body, ip).run();
  return json({ ok: true, pending: true }, 201);
};
