# Zoe & Milo episode engine (daily episode procedure)

Channel: YouTube via Windsor (account id 228185). Characters: Zoe (fox), Milo (hedgehog), Pip (bird), Fiona (frog), Bruno (beaver).
Output: ~5 min 1920x1080 mp4, English narration (Kokoro af_heart), burnt-in captions, original story each episode.

## Setup (fresh session)
pip install --break-system-packages cairocffi kokoro-onnx soundfile onnxruntime numpy; need ffmpeg.
Model files to /home/claude/tts: kokoro-v1.0.onnx, voices-v1.0.bin (from github.com/thewh1teagle/kokoro-onnx releases, model-files-v1.0).
Copy engine/long_engine.py to work dir as longN.py; replace "long4/" paths with "longN/" and the output name.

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
