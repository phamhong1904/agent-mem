const EMAIL_RE = /^[^\s@]{1,64}@[^\s@]{1,190}\.[A-Za-z]{2,24}$/;

function json(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
  });
}

async function sha256hex(s) {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('');
}

export async function onRequestPost({ request, env }) {
  if (!env.WAITLIST) return json({ ok: false, error: 'waitlist storage not configured' }, 500);

  let body;
  try {
    body = await request.json();
  } catch {
    return json({ ok: false, error: 'invalid json' }, 400);
  }

  const email = String(body.email || '').trim().toLowerCase();
  if (!EMAIL_RE.test(email) || email.length > 254) {
    return json({ ok: false, error: 'invalid email' }, 400);
  }

  // simple flood guard: max 1 write per hashed email key per request burst
  const hash = await sha256hex(email);
  const key = `wl:${hash}`;
  const existing = await env.WAITLIST.get(key);
  if (existing) return json({ ok: true, duplicate: true });

  const rec = {
    email,
    ts: new Date().toISOString(),
    src: (body.src || '').slice(0, 40),
  };
  await env.WAITLIST.put(key, JSON.stringify(rec));

  const prev = parseInt((await env.WAITLIST.get('count')) || '0', 10) || 0;
  await env.WAITLIST.put('count', String(prev + 1));

  return json({ ok: true, duplicate: false });
}

export async function onRequestGet() {
  return json({ ok: false, error: 'use POST' }, 405);
}
