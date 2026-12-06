# Daily Sweetys Spa posts (5 a day, Hunter's mix from 2026-12-06)

Every day = 5 posts on Instagram, Facebook and TikTok:
- 8:00 AM carousel (3 slides: product A, product B, end slide with logo + "Sweety's Spa" + sweetysspa.com; same background on all 3)
- 10:30 AM regular single-product post
- 1:00 PM informational/educational post (how to use a product, uses, benefits, health product tips)
- 4:00 PM regular single-product post
- 7:00 PM carousel
Mix higher- and lower-priced items every day, and inside each carousel pair one higher-priced with one lower-priced item. Rotate categories, keep it aesthetic.
Times are Vancouver local. BC is on permanent UTC-7 since Mar 8 2026 (no more clock changes), so UTC = 15:00, 17:30, 20:00, 23:00, 02:00(+1). Always compute with zoneinfo America/Vancouver (check_queue.py does).
Buffer free plan: max 10 scheduled posts per channel = 2 days.

HARD RULE (Hunter, 2026-12-06): every day must have all 5 posts on every channel, without fail.
Each run (8:41 PM main, 11:23 AM backup):
a. `cd social/build && python3 check_queue.py` -> lists missing future slots for today + tomorrow, free room, errored posts.
b. Fill every missing slot first (oldest first, right kind: carousel/regular/info), using backlog.json or new builds.
c. If full_day_fits, add the next full day (5 posts) after last_scheduled. Never add a partial day beyond tomorrow.
d. Re-run check_queue.py; it must exit 0. Re-create any errored post that has not gone out.
e. If any slot cannot be filled (no fresh products, Buffer error, image host down), say so at the top of the summary and message the coordinator.

Regular-slot backlog: social/build/backlog.json holds finished regular posts (img + text) that were never posted. Use them first for regular slots (remove each from the file when scheduled, commit). When empty, build new regular posts.

1. Products: https://sweetysspa.com/products.json?limit=250&page=N and /collections/<handle>/products.json. In stock only. Never reuse anything in project memory featured-products.md. Categories: pet-space, kitchen-essentials, bath-rituals, digital-health, sips-of-serenity, beauty-gadget, balms-that-care-for-you, aroma-ambiance-essentials, the-jewelry-collection, k-beauty-glow (when in stock). Exact title, price of the first available variant in CAD (use "From" if variants differ; compare_at as strikethrough only if higher).
2. Photos: image src path after /0885/ -> download https://sweetysspa.com/cdn/shop/<that path> (cdn.shopify.com is blocked). Use the original file as-is (cropping only via object-position). Avoid photos with supplier text or other brands' logos when a clean one exists.
3. Build: write a spec (see build/spec-2026-12-06-mix.json), run `node social/build/build.js spec.json out/`. Layouts: card, arch, split (regular); slide + end (carousel, set idx/of and the same bg on all 3; bg one of linen, cozy, silk, marble or omit for blush gradient); info (headline, steps[], note). Logo = social/assets/logo.jpg (real file). Look at every PNG before scheduling.
4. Host: copy PNGs to social/images/ with new unique names, commit and push to branch claude/project-thread-vke6m6; URL = https://raw.githubusercontent.com/HunterDBN/Sweetys-spa-/claude/project-thread-vke6m6/social/images/<name>.png (check 200).
5. Captions: hook, benefit, personal-growth line, CTA with price + sweetysspa.com, product or collection URL, 5 hashtags. Carousels say "Swipe". Info posts say "Save this". Emojis only at line ends. No header-plus-bullet lists.
6. Schedule: `python3 social/build/schedule.py plan.json` (use "imgs": [3 urls] for carousels). Verify counts afterwards.
7. Append the products to featured-products.md in project memory and copy PNGs + captions to /mnt/project-files/buffer-posts/batch-<date>/.
