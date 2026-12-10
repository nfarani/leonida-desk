// Reader comments, stored in Cloudflare D1 (binding COMMENTS). Every comment waits for the editor's
// approval on /moderate/ before it is shown. No accounts and no emails: a display name, the text, and
// a salted hash of the sender's IP address that is used only to slow down spam.
import { env } from 'cloudflare:workers';

export type Comment = { id: number; slug: string; name: string; body: string; status: string; created_at: string };

type Env = { COMMENTS: D1Database; IP_SALT?: string; MODERATION_TOKEN?: string };
export const cfEnv = env as unknown as Env;

export const LIMITS = { name: 40, body: 2000, perIpPer10Min: 5, minSecondsOnPage: 3, maxLinks: 2 };

export async function ipHash(request: Request): Promise<string> {
  const ip = request.headers.get('CF-Connecting-IP') ?? 'unknown';
  const data = new TextEncoder().encode(`${cfEnv.IP_SALT ?? 'leonida'}:${ip}`);
  const digest = await crypto.subtle.digest('SHA-256', data);
  return [...new Uint8Array(digest)].map((b) => b.toString(16).padStart(2, '0')).join('');
}

/** Collapse whitespace runs and drop control characters; keep line breaks. */
export function clean(text: unknown, max: number): string {
  return String(text ?? '')
    .replace(/[\u0000-\u0009\u000B-\u001F\u007F]/g, '')
    .replace(/\r\n?/g, '\n')
    .replace(/\n{3,}/g, '\n\n')
    .trim()
    .slice(0, max);
}

/** Constant-time comparison for the moderation token. */
export function sameToken(a: string, b: string): boolean {
  if (!a || !b || a.length !== b.length) return false;
  let diff = 0;
  for (let i = 0; i < a.length; i++) diff |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return diff === 0;
}
