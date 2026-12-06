# Daily Sweetys Spa posts (4 a day)

Slots (Pacific): 9:00 AM, 12:00 PM, 3:00 PM, 7:00 PM. PST = UTC-8 (17:00, 20:00, 23:00, 03:00Z next day); PDT from Mar 8 2027 = UTC-7.
Buffer free plan: max 10 scheduled posts per channel. Each run: count scheduled posts, then fill the next empty slots after the last scheduled one (normally 4 per run).

1. Products: https://sweetysspa.com/products.json?limit=250&page=N and /collections/<handle>/products.json. In stock only. Never reuse anything in project memory featured-products.md. Alternate single products and category promos (pet-space, kitchen-essentials, bath-rituals, beauty-gadget, balms-that-care-for-you, aroma-ambiance-essentials, the-jewelry-collection, k-beauty-glow if in stock). Exact title, current CAD price (show compare_at as strikethrough only if higher).
2. Photos: download from https://sweetysspa.com/cdn/shop/files/<file> (cdn.shopify.com is blocked). Use as-is (cropping via object-position only).
3. Build: write a spec like build/spec-2026-12-06.json, run `node social/build/build.js spec.json out/`. Layouts: card, arch, split. Logo = social/assets/logo.jpg (real file). Look at every PNG before scheduling.
4. Host: copy PNGs to social/images/ with new names, commit and push to branch claude/project-thread-vke6m6; URL = https://raw.githubusercontent.com/HunterDBN/Sweetys-spa-/claude/project-thread-vke6m6/social/images/<name>.png (check 200).
5. Captions: hook, benefit, personal-growth line, CTA with price + sweetysspa.com, product URL, 5 hashtags. Emojis only at line ends. No header-plus-bullet lists.
6. Schedule: `python3 social/build/schedule.py plan.json` (IG, FB, TikTok).
7. Append the products to featured-products.md in project memory and copy PNGs + captions to /mnt/project-files/buffer-posts/batch-<date>/.
