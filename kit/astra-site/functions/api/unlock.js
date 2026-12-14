// Cloudflare Pages Function: POST /api/unlock {"id": "<post id>"}
// Counts kit unlocks per X post per day in D1 (binding name: DB).
// Stores only the numeric post ID (or a platform code: ig, li, rd, th, tt, fb, yt) and the date. No IP, user agent or cookies.
// Always answers 204 so the page never blocks the download on an error.

export async function onRequestPost({ request, env }) {
  try {
    const body = await request.json();
    const raw = String((body && body.id) || "");
    const id = /^(\d{5,25}|ig|li|rd|th|tt|fb|yt)$/.test(raw) ? raw : "other";
    const day = new Date().toISOString().slice(0, 10);
    if (env.DB) {
      await env.DB.prepare(
        "INSERT INTO unlocks (post_id, day, n) VALUES (?1, ?2, 1) " +
        "ON CONFLICT(post_id, day) DO UPDATE SET n = n + 1"
      ).bind(id, day).run();
    }
  } catch (e) {
    // Fail open: counting is never allowed to break the page.
  }
  return new Response(null, { status: 204 });
}
