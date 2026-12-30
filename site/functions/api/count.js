export async function onRequestGet({ env }) {
  try {
    const n = parseInt((await env.WAITLIST.get('count')) || '0', 10) || 0;
    return new Response(JSON.stringify({ ok: true, count: n }), {
      headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
    });
  } catch {
    return new Response(JSON.stringify({ ok: false, count: 0 }), {
      status: 200,
      headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
    });
  }
}
