# Daily Sweetys Spa posts

## HOLIDAY SALE MODE: Dec 13 to Dec 28 2026 (Hunter, 2026-12-13). Overrides the 5-a-day mix below on those dates.
Hunter: "Christmas/snow/holidays/winter sale ... bursting with christmas, stocking over the fireplace vibe, gingerbread, Santa hats, snow. 8 posts a day, very sale and product focused, carousels as an informative explanation of the product (uses, benefits), logo and website always on the last slide, spread the posts out through the day." Back to the normal mix below on Dec 29.
- 8 posts a day on Instagram, Facebook and TikTok. Slots (Vancouver): 7:30 AM, 9:30 AM, 11:30 AM, 1:30 PM (how-to focus), 3:30 PM, 5:30 PM, 7:30 PM, 9:30 PM. UTC (permanent UTC-7): 14:30, 16:30, 18:30, 20:30, 22:30, 00:30+1, 02:30+1, 04:30+1.
- Mostly explainer carousels (5 slides: hero, what it does, how to use, why it's worth it, end slide with logo + Sweety's Spa + sweetysspa.com). Use 5 to 6 carousels + 2 to 3 singles a day (singles for products with only 1 to 3 photos, e.g. jewelry). 8 fresh products a day, rotate categories (pet, lip care, kitchen/hosting, skin care, digital health, sips, jewelry, gadgets), mix price points. Lean into gift/holiday products (Christmas pet clothes, gingerbread/peppermint lip balms, hot chocolate, hosting gifts).
- Sale focus: always show the real compare_at as strikethrough when higher, and "save": "Save $X" (real compare_at minus price, whole dollars) on the hero slide/single. Never invent discounts or deadlines.
- Builder: every spec item gets "theme": "xmas" and a bg of xmas-fire (fireplace + stockings), xmas-ginger (gingerbread/candy cane flat lay), xmas-snow (snowy pine + ornaments) or xmas-gifts (Santa hat, cocoa, gifts, tree). Theme adds snowfall, red pill with a drawn Santa hat, deep red URL bar, cream backdrops behind headlines. Backgrounds are AI-made in Canva (design DAHdl5IJ6PU); logo and product photos are still the real files.
- Fast path: social/build/holiday/. Write day-YYYY-MM-DD.py (see the Dec 13 and 14 examples; car() and single() from mk.py), PH=<photo folder> python3 it, `node social/build/build.js spec.json out/`, LOOK at every PNG, copy to social/images/, push, write capNN.py captions (dict C), then `python3 holiday/plan_day.py DATE PREFIX e1,e2,s1,... capNN ready/plan-DATE.json` (checks URLs = 200) and `python3 fill_ready.py`.
- Buffer free plan = 10 scheduled posts per channel, so only ~1 day fits. Build each day completely into social/build/ready/plan-DATE.json; fill_ready.py schedules whatever fits now and the rest waits. check_queue.py marks those slots built_in_ready_plan and exits 0 while they only wait for room; it exits 1 if a slot has no built post or there is room to fill now (then run fill_ready.py).
- Evening run (8:41 PM): fill_ready.py, then build the day after tomorrow into ready/ if it is not built yet (so a day is always built ahead), fill_ready.py again, check_queue.py must exit 0. Backup run (11:23 AM): fill_ready.py + check_queue.py; build anything missing.
- Hosting branch for holiday images: claude/project-thread-v4mr68 (never delete it). The fetch-social-images Action also runs on that branch.
- Dec 13 and Dec 14 done in thread "Build holiday sale posts, 8 daily".
- Dec 15 built by the evening run of Dec 13 (day-2026-12-15.py, cap15.py, ready/plan-2026-12-15-holiday.json). Explain-slide names over 110 characters now render at 16px so the Santa-hat pill does not cover them. The pre-holiday Dec 13/14 posts (Heritage Salve, talking dog buttons, fireweed tea, eggshell cup, smart scale, tallow bundles, dog puzzle toy, Wild Bloom, Peach Blossom necklace, smart water bottle) were removed from Buffer unposted; they may be used again.
- Dec 16 built by the evening run of Dec 14 (day-2026-12-16.py, cap16.py, ready/plan-2026-12-16-holiday.json).
- Dec 17 built by the evening run of Dec 15 (day-2026-12-17.py, cap17.py, ready/plan-2026-12-17-holiday.json).
- Dec 18 built by the evening run of Dec 16 (day-2026-12-18.py, cap18.py, ready/plan-2026-12-18-holiday.json).
- Dec 19 built by the evening run of Dec 17 (day-2026-12-19.py, cap19.py, ready/plan-2026-12-19-holiday.json).
- Dec 20 built by the evening run of Dec 18 (day-2026-12-20.py, cap20.py, ready/plan-2026-12-20-holiday.json).
- Dec 21 built by the evening run of Dec 19 (day-2026-12-21.py, cap21.py, ready/plan-2026-12-21-holiday.json).
- Dec 22 built by the evening run of Dec 20 (day-2026-12-22.py, cap22.py, ready/plan-2026-12-22-holiday.json).
- Dec 23 built by the evening run of Dec 21 (day-2026-12-23.py, cap23.py, ready/plan-2026-12-23-holiday.json). The store answers 429 (retry-after 60, for several minutes) on products.json if the feeds are fetched in parallel: fetch one at a time, and if limited use the /collections/<handle> HTML pages for handles, then /products/<handle>.js one by one (prices in cents).
- Dec 24 built by the evening run of Dec 22 (day-2026-12-24.py, cap24.py, ready/plan-2026-12-24-holiday.json). products.json stayed at 429 for several minutes; collection pages + /products/<handle>.js worked. Photo URLs need /cdn/shop/files/<file>.
- Dec 25 built by the evening run of Dec 23 (day-2026-12-25.py, cap25.py, ready/plan-2026-12-25-holiday.json). products.json pages 1 to 5 worked when fetched one at a time with a 3 second pause. End-slide tagline shortened in mk.py so it no longer touches the card edges.
- Dec 26 built by the evening run of Dec 24 (day-2026-12-26.py, cap26.py, ready/plan-2026-12-26-holiday.json).
- Dec 27 built by the evening run of Dec 25 (day-2026-12-27.py, cap27.py, ready/plan-2026-12-27-holiday.json). Explain-slide names over 90 characters now render at 16px (was 110) so they clear the pill.
- Dec 28 (last holiday day) built by the evening run of Dec 26 (day-2026-12-28.py, cap28.py, ready/plan-2026-12-28-holiday.json). Explain-slide names over 50 characters now render at 18px so the Santa hat clears two-line names. Next build is Dec 29, back to the normal 5-a-day mix, no xmas theme.
- Dec 29 built by the evening run of Dec 27 (spec-2026-12-29.json, holiday/cap29.py, ready/plan-2026-12-29.json). plan_day.py now uses the normal 5 slots outside Dec 13-28: `PYTHONPATH=holiday python3 holiday/plan_day.py 2026-12-29 dec29 e1,e2,e3,s1,e4 cap29 ready/plan-2026-12-29.json`. Still unposted from the old Dec 13 batch, with specs in spec-2026-12-13.json on branch claude/project-thread-hl008d: talking dog buttons, fireweed tea, eggshell cup, smart scale (recheck price, stock and claims before use).
- Dec 30 built by the evening run of Dec 28 (spec-2026-12-30.json, holiday/cap30.py, ready/plan-2026-12-30.json). It used those four old Dec 13 posts plus the snack bags. The cozy bg has pine and fairy lights, so it reads as Christmas; use linen, silk, marble or blush outside the holidays.
- Dec 31 built by the evening run of Dec 29 (spec-2026-12-31.json, holiday/cap31.py, ready/plan-2026-12-31.json). The linen bg has roses behind the top right corner, so carousel headlines are hard to read on it; silk, marble and blush read clearly.
- Jan 1 2027 built by the evening run of Dec 30 (spec-2027-01-01.json, holiday/cap01.py, ready/plan-2027-01-01.json). products.json was at 429 for most of the run, but page 3 alone has over 100 unused in-stock items (kitchen, pet, hair care, fashion, makeup, bags).
- Jan 2 2027 built by the backup run of Jan 1 (spec-2027-01-02.json, holiday/cap02.py, ready/plan-2027-01-02.json). The store still answered 429 to curl from the container after 14 hours, but the WebFetch tool read /products/<handle>.js (price in cents, compare_at, available, images, description) without trouble, one product at a time; photos came from /cdn/shop/files/. Handles come from /sitemap.xml. Checked in stock and unused on Jan 1: heart-glass-spray-bottle ($16.00), couple-bathrobe-long-pajamas-homewear ($54.99, was $78.99, size L only). golden-milk-forest-latte is sold out.
- Jan 3 2027 built by the evening run of Jan 1 (spec-2027-01-03.json, holiday/cap03.py, ready/plan-2027-01-03.json), again with WebFetch because curl still got 429. Checked in stock and unused on Jan 1: 4-tier-shoe-rack-for-entryway ($101.99), hand-coffee-machine-home-coffee-grinder-coffee-grinder-hand-pepper-mill ($25.99), remote-control-electric-cat-toy-relieving-stuffy-pet-products ($31.99, was $48.99, photos carry supplier text), led-wall-lamp-nordic-minimalist-bedroom-bedside-lamp (from $57.99, was $82.99). Skip the pink 4KG women's dumbbell: its photos show other colours.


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
