# Daily Sweetys Spa posts (5 a day)

## The mix (Hunter, 2026-12-07; applies from Dec 10 2026, Dec 9 and earlier keep the old mix)
Hunter wants mostly carousels that explain the product. Every day = 5 posts on Instagram, Facebook and TikTok:
- 8:00 AM explainer carousel
- 10:30 AM explainer carousel
- 1:00 PM explainer carousel, how-to focus (this replaces the old informational post: pick a product where "how to use" really matters, e.g. teas, balms, gadgets, skincare)
- 4:00 PM single-product post (card, arch or split)
- 7:00 PM explainer carousel
That is 4 carousels + 1 single = 5 fresh products a day. Mix higher- and lower-priced items across the day and rotate categories (no two carousels from the same category on one day). Keep it aesthetic.

Explainer carousel = ONE product, 5 slides, same bg on all 5 (linen, cozy, silk, marble, or omit for blush gradient), idx 1..5, of 5:
1. `slide`: product hero. Real photo, kicker, short headline, exact name + price (was-price if on sale).
2. `explain` kicker "What it does": `body` (one sentence) + up to 3 `points`. What the product is and what it does for you.
3. `explain` kicker "How to use": `steps` (3 to 4 short numbered steps, from the product description or common use; never invent claims).
4. `explain` kicker "Why it's worth it" (or "Why you'll love it"): up to 3 `points` on why to buy (value vs alternatives, feel, gifting, made in Canada, sale price).
5. `end`: big logo + "Sweety's Spa" + sweetysspa.com.
Each `explain` slide needs photo (use a different real store photo of the same product on each slide when there are several), name, price, optional `note` (one short italic line). Keep each slide's text under ~300 characters and items under ~90 characters each. Facts only from the store page (product description, specs); no medical claims, no invented discounts. See build/samples/spec-explainer-carousel.json.

Times are Vancouver local. BC is on permanent UTC-7 since Mar 8 2026 (no more clock changes), so UTC = 15:00, 17:30, 20:00, 23:00, 02:00(+1). Always compute with zoneinfo America/Vancouver (check_queue.py does).
Buffer free plan: max 10 scheduled posts per channel = 2 days.

HARD RULE (Hunter, 2026-12-06): every day must have all 5 posts on every channel, without fail.
Each run (8:41 PM main, 11:23 AM backup):
a. `cd social/build && python3 check_queue.py` -> lists missing future slots for today + tomorrow, free room, errored posts.
b. Fill every missing slot first (oldest first, right kind per the mix above for that date), using backlog.json or new builds.
c. If full_day_fits, add the next full day (5 posts) after last_scheduled. Never add a partial day beyond tomorrow.
d. Re-run check_queue.py; it must exit 0. Re-create any errored post that has not gone out.
e. If any slot cannot be filled (no fresh products, Buffer error, image host down), say so at the top of the summary and message the coordinator.

Single-slot backlog: social/build/backlog.json holds finished single posts (img + text) that were never posted. Use them first for the 4 PM single slot (remove each from the file when scheduled, commit). When empty, build new single posts.

1. Products: https://sweetysspa.com/products.json?limit=250&page=N and /collections/<handle>/products.json. In stock only. Never reuse anything in project memory featured-products.md. Categories: pet-space, kitchen-essentials, bath-rituals, digital-health, sips-of-serenity, beauty-gadget, balms-that-care-for-you, aroma-ambiance-essentials, the-jewelry-collection, k-beauty-glow (when in stock). Exact title, price of the first available variant in CAD (use "From" if variants differ; compare_at as strikethrough only if higher). Read body_html for the what-it-does / how-to-use facts.
2. Photos: image src path after /0885/ -> download https://sweetysspa.com/cdn/shop/<that path> (cdn.shopify.com is blocked). Use the original file as-is (cropping only via object-position). Avoid photos with supplier text or other brands' logos when a clean one exists.
3. Build: write a spec, run `node social/build/build.js spec.json out/`. Layouts: card, arch, split (single); slide + explain + end (carousel); info (legacy). Logo = social/assets/logo.jpg (real file). Look at every PNG before scheduling (logo uncropped, URL large, name and price exact, no text overflowing the cards).
4. Host: copy PNGs to social/images/ with new unique names, commit and push to branch the current run's thread branch (Dec 14 images: claude/project-thread-hl008d; Dec 13: claude/project-thread-eyt08u; claude/project-thread-kbemav from 2026-12-08; older posts stay hosted on claude/project-thread-vke6m6, never delete it); URL = https://raw.githubusercontent.com/HunterDBN/Sweetys-spa-/claude/project-thread-kbemav/social/images/<name>.png (check 200).
5. Captions: hook, benefit, personal-growth line, CTA with price + sweetysspa.com, product URL, 5 hashtags. Carousels say "Swipe" (e.g. "Swipe to see how it works"). The how-to carousel also says "Save this". Emojis only at line ends. No header-plus-bullet lists.
6. Schedule: `python3 social/build/schedule.py plan.json` (use "imgs": [5 urls] for carousels). Verify counts afterwards.
7. Append the products to featured-products.md in project memory and copy PNGs + captions to /mnt/project-files/buffer-posts/batch-<date>/.
