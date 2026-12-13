# Story Reels Kit: the free kit and its page

- `story-organic-kit/`: the story-reels Claude skill (one skill, a file per stage), templates and worked example (from the CheerMyRun chat, reviewed 9 Dec 2026: no client, product or platform names; the line pointing to the unreleased ads kit removed). The prompt lint was tested on a good and a bad prompt. Nobody has run the skills end to end yet.
- `site/public/`: the page (`index.html`) and `story-reels-kit.zip` (the kit, rebuild it when the kit changes).
- `site/functions/api/unlock.js`: counts unlocks per X post per day. Stores only the post ID and the date. Fails open, so the download never breaks.
- `schema.sql`: the one table.

Publish only `site/`. Never publish the repo root (`docs/` holds client names and numbers).

## Deploy on Cloudflare Pages (not done yet, needs Taimur's OK on the page)
1. `npm i -g wrangler`, then `wrangler login` (Taimur signs in himself in the browser).
2. `wrangler d1 create story-kit` and note the database id.
3. `wrangler d1 execute story-kit --remote --file=kit/schema.sql`
4. `cd kit/site` then `wrangler pages deploy public --project-name story-reels-kit`
5. In the Cloudflare dashboard: Pages project > Settings > Bindings > add D1 binding `DB` = story-kit, then redeploy.

Free limits (Cloudflare docs, checked 9 Dec 2026): D1 allows 100,000 rows written a day on the free plan, so tens of thousands of unlocks a day. Workers KV allows only 1,000 writes a day, which is why it isn't used.

## Which post brought the most unlocks
`wrangler d1 execute story-kit --remote --command "SELECT post_id, SUM(n) AS unlocks FROM unlocks GROUP BY post_id ORDER BY unlocks DESC"`

The post ID is the number in the post's URL (x.com/taimurcgi/status/<id>). Counts are unlocks, not people: one person can unlock twice.

## Local preview
`python -m http.server 8765 --directory kit/site/public`. The counter doesn't run locally (the page still unlocks, which shows fail-open works).
