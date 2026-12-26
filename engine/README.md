# Zoe & Milo episode engine (daily episode procedure)

Channel: YouTube via Windsor (account id 228185). Characters: Zoe (fox), Milo (hedgehog), Pip (bird), Fiona (frog), Bruno (beaver).
Output: ~5 min 1920x1080 mp4, English narration (Kokoro af_heart), burnt-in captions, original story each episode.

## Setup (fresh session)
pip install --break-system-packages cairocffi kokoro-onnx soundfile onnxruntime numpy; need ffmpeg.
Model files to /home/claude/tts: kokoro-v1.0.onnx, voices-v1.0.bin (from github.com/thewh1teagle/kokoro-onnx releases, model-files-v1.0).
Copy engine/long_engine.py to work dir as longN.py; replace "long5/" paths with "longN/" and the output name.

## Make an episode
1. Write NEW story: replace the list S=[...] in the file. Each scene is (setting, action, "line1|line2", [(sec,"sfx"),...]).
   settings: meadow, forest, hill, rain, rainbow, pond, dusk, night. Use "rainbow" only for rainbow scenes.
   actions that work: title (first), wake, meet, walk, sit, party, frogidle (pond, frog+Pip), beaver, end (last, night).
   ~34 scenes, 2 short sentences each, total ~5 min. Gentle plot, kind moral. sfx names: f h chirp steps peep wind splash ribbit sad beaver thunder twinkle hoot snore.
2. python3 longN.py test <some ids> -> view long4/sheet.png; fix visuals.
3. Render: run `render 0` and `render 1` in parallel (background), then `join` -> mp4. Check duration (ffprobe), volumedetect.
4. Thumbnail (thumb_template.py), SRT subtitles (en from CAP timings, translate sk cs de es: see translations_example.py), description with chapters (description_example.txt).
5. Push mp4+thumbnail to GitHub repo davidgoldyniak/Milo-and-Zoe under epN/ (git push works), use raw.githubusercontent.com URL for Windsor youtube_upload_video (unlisted, made_for_kids true, category 1), set thumbnail with youtube_update_video_thumbnail.
6. Windsor free plan: 1 upload/day.
7. YouTube Studio (Claude in Chrome, needs PC on): AI content = Yes, video language English (Australia), upload subtitles sk/cs/de/es (Studio translations page, "S casovanim"). Then set public via youtube_update_video_details.
   If Chrome is unavailable: leave the video UNLISTED and tell the user what is missing (never public without AI disclosure).
8. Delete episode mp4 from the repo afterwards if size grows (git history keeps it).

## Update (ep5 learnings)
- engine/long_engine.py is now the episode 5 file (settings per scene: night/dusk look right for evening stories; dusk has no pond or frog in party scenes, so avoid mentioning the pond there).
- Subtitle languages must first be added in Studio > Titulky > "Pridat jazyk" (Nemcina, Slovencina, Cestina, Spanielcina). Then per language: click the row's pencil, "Nahrat subor", radio "S casovanim", "Pokracovat", find the file-input in the dialog "Vyberte typ suboru s titulkami" (ref changes each time), file_upload the srt (sk/cs/de/es from subsN/), click "Zverejnit" at about (1087,79).
- Facebook: facebook_organic_create_video_post (account 1550067841519818) with the raw GitHub URL works (full video).
- TikTok (account zoe_and_milo): Windsor refuses GitHub URLs (not a verified domain; support ticket 77822903 sent). Workaround: make a 640x360 copy under 3.8 MB: ffmpeg -i in.mp4 -vf scale=640:360 -c:v libx264 -preset slow -b:v 52k -maxrate 66k -bufsize 132k -pix_fmt yuv420p -c:a aac -b:a 32k -ac 1 -ar 24000 tt.mp4 ; open tiktok.com/tiktokstudio/upload in Chrome (must be logged in as zoe_and_milo), file_upload into the hidden file-input, set caption, expand "Zobrazit viac", switch ON "Obsah vytvoreny pomocou AI", click "Zverejnit". TikTok then reviews the video before it becomes public.

## Update (ep6 learnings)
- engine/long_engine.py is now the episode 6 file; engine/r2.py (helpers, fox/hedgehog drawing, old sfx) was missing from the repo and was reconstructed in ep6 - keep it next to the engine (copy both to the work dir, mkdir long6, speech cache is long6/sp.pkl: delete it after changing the story).
- The engine has scene-index specific code (frogidle index 26, beaver when frogidle index>=19, frog+beaver in sit/end at index>=30, lodge/snowman actions). Safe actions: title, wake, walk, sit, end, frogidle (early), meet (meadow/rain only). fireflies_overlay is a no-op now.
- Subtitles: translations_example.py is now the ep6 text (dict T, 69 lines = title + 2 per scene); SRT timings from CAP/start/DUR.

## Update (ep7 learnings)
- engine/long_engine.py is now the episode 7 file (Christmas, long7/ paths). New helpers: star5, xtree, gift, starglow; new actions xmas0-xmas4 (tree: bare, decorated, star flies up, lit, gifts) and starfind/starget; sit/end after index 33 draw the lit tree + owl. gen_subs.py (SRT from CAP + translations_example.py = ep7 text, 71 lines) and thumb7.py are included; story text of ep7 in story_ep7.py. From now on: winter/snow themes only (snow, snowforest, snowdusk, snownight settings).
- Scene indexes are still hard-coded (xmas overlay i>=33, lodge/snowman dicts). Check `test` sheet after every story change.

## Update (ep8 learnings)
- engine/long_engine.py is now the episode 8 file (Sleepy Bear, long8/ paths; story_ep8.py, trans8.py, gen_subs8.py, thumb8.py). New: bear(), den(), sleepbear() and actions bear, bearsad, bearden0-3 (den bed/door progress is keyed to scene indexes 18,19,24 - check `test`). sit/end overlay (den + sleeping bear) starts at DENFROM=30. New sfx "bear". Pip/Milo/Zoe layout as before. patch8.py is the one-off script that produced it from the ep7 file.
- Work dir used: copy long_engine.py as longN.py and r2.py; mkdir longN; kokoro model files via curl from the github release.

## Update (ep9/ep10 learnings)
- ep9 = Little Snowman (long9.py), ep10 = Winter Lantern (long10.py; story, trans10.py, gen_subs10.py, thumb10.py). For a new episode copy longN.py -> long(N+1).py via sed (long9/ -> long10/ paths), replace the list S; set SNOWFROM=999 if the story has no snowman scenes. Safe actions: title, wake, walk, slide, owl, sit, fire, end.
- Kokoro model: curl from github release into /home/claude/tts. Render ~3 min with 2 parallel `render 0/1` processes.
- Studio flow works: details page "Zobrazit viac" (ytcp-button#toggle-button) -> AI radio "Ano" -> video language dropdown -> Ulozit (ytcp-button#save). Subtitles: add languages via "Pridat jazyk" (scroll_to the option ref, click), then per row hover + click pencil at x~655, click "Nahrat subor" (300,205), "Pokracovat" (800,379), file_upload into the last dialog file-input, "Zverejnit" (1087,79).
- TikTok upload: file-input is the `button type=file` in the tabpanel; AI toggle at "Obsah vytvoreny pomocou AI" after "Zobrazit viac".
