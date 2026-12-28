# Supplier video reposts

Hunter drops supplier clips in Drive. GitHub Actions adds the Sweety's Spa outro and makes a 1080x1920 file under 100 MB.
The daily run writes the caption and schedules the video on Instagram, Facebook and TikTok through Buffer.

- Never download from Instagram or TikTok. Only use clips Hunter put in the Drive folder.
- No medical claims. Credit the supplier and link sweetysspa.com in every caption.
- Up to 2 videos a day, oldest clips first. The rest wait for the next day.
- No daily summary in chat. Tell Hunter only when something fails or needs a decision from them.

## Daily run

1. **Find new clips.** Search Drive for `'<drive_folder_id>' in ancestors and mimeType contains 'video/'` (ids are in
   `config.json`). Skip the outro and every id that has a file in `clips/`. No new clips: go to step 6, then stop.
2. **Start the render.** On a `claude/...` branch made from the default branch, add `clips/<Drive id>.json` with `clip_id`,
   `clip_name` and `due_at` (UTC). Video slots are 2:30 PM and 5:30 PM Vancouver time. Push. The "Render supplier videos"
   workflow puts the finished file on the `video-files` branch in about 2 minutes.
3. **Watch the video.** Fetch `video-files` and look at frames from the whole video. Check:
   - The supplier and product. Use the file name first, then what the video shows. The product must be on
     sweetysspa.com and in stock: copy its exact name and current CAD price from `products.json`.
   - Another brand's outro or logo (Holistix Health, A Mother's Passion): set `clip_end` to the second before it starts, push
     again and look at the new file.
   - The outro is complete, with sweetysspa.com under the logo.
   - A supplier or product you can't identify: set `"do_not_post": true` and ask Hunter. Post the other clips.
   Hunter chose on 2026-12-28 to post every clip, even when the supplier's own on-screen text makes a medical claim.
   The caption still makes none.
4. **Write the caption.** Add `supplier`, `product` and `caption`. Strong hook, benefit, a line of personal growth, price and
   product link, "Video: <supplier>", 5 hashtags. Emojis only at line ends. No medical claims, even if the product page has them.
5. **Merge and schedule.** Open a pull request to the default branch, merge it, then run `python3 post.py` in this folder. It skips
   what is already scheduled, so it is safe to repeat. A new file can take 5 minutes to come online.
6. **Move finished clips.** When every video in "Supplier clips" has a record here and is scheduled, move that whole Drive folder into
   "Done", rename it to the date, create a new empty "Supplier clips" folder in its place and update `clips_folder_id`. The Drive
   connection can only move folders it made, not Hunter's own files. A clip that lands in "Done" without a record is still found by
   step 1. The records in `clips/` are what stops a clip from posting twice.

Buffer holds 10 scheduled posts per channel, shared with the daily image posts. Those fill all 10 places in the evening and leave
at least 2 free after the 10:30 AM post, so schedule videos after 10:30 AM, for the same day only.
