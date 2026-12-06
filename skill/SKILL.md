---
name: zhongwen-lesson-video
description: Make the next episode of the Zhongwen Chinese-lesson videos for TikTok/YouTube (horizontal 1920x1080, English-speaking complete beginners, "N1 考前突击" knowledge-video style with word-wall hook, cream lesson cards, quiz, say-it drill, app card and safe outro). Use when the user asks for 下一期/下一条汉语课/中文学习视频/a new Chinese lesson video, or to fix/re-render EP01/EP02.
---

# Zhongwen lesson videos

Everything is code-rendered (PIL → ffmpeg), voices are free Edge neural TTS, music is the user's reference track. One episode = one folder with `config.json` + `episode.py`; the shared engine does the rest.

## Paths
- Kit (engine, scripts, sfx, venv): `/Users/Zhuanz/中文学习 app/content-runs/tiktok-lessons/kit/`
- Episodes (source): `.../tiktok-lessons/episodes/<epNN-slug>/{config.json, episode.py}` — copy `ep02-order-food` as the template.
- Work output (audio, stills, segments, review sheets): `.../tiktok-lessons/work/<epNN-slug>/` (set in config `workdir`).
- Final video: config `output` (default `~/Downloads/<slug>-EPNN.mp4`).
- App assets: `/Users/Zhuanz/中文学习 app/产品介绍素材/` — **re-read this folder every time** (icon/logo/name files get replaced). Product copy rules: `产品介绍-可直接复制.md` section "不要写的".
- Style reference video: `~/Downloads/soutuya-1a24a86fe26-1cb859538.MP4` (N1 考前突击). Music: `~/Downloads/soutuya-1a24a87caf7-14feb49ad.MP4`.
- Decisions: `/Users/Zhuanz/中文学习 app/decisions.md` (append chairman decisions the same turn).
- GitHub (public): https://github.com/bobhere/zhongwen-lesson-video-skill — never commit keys, emails, music, screenshots — layout `skill/SKILL.md`, `kit/`, `episodes/`. After changing the skill/kit or adding an episode: `gh repo clone bobhere/zhongwen-lesson-video-skill "$TMPDIR/zlv"`, copy the changed files in, commit (no `.venv`, `work/`, music, screenshots), push.

## Workflow (≈ 40–60 min of work, render ≈ 6 min)
1. **Plan the lesson** (write it before coding; show the user the outline + time estimate):
   - Topic = one survival situation for zero-level learners (EP01 basics, EP02 ordering food; next ideas: numbers & prices / asking directions / introducing yourself / taxi / shopping).
   - 4 sections ("Step 1–4" or "Secret 1–3"), each one tiny idea with a visual trick (character = picture, blocks that snap together, tone graph, swap one word). Max ~5 new Chinese items per section.
   - Then: pop quiz (3 Qs, 3-s countdown, a funny wrong option), say-it drill (5 phrases: meaning → normal → pause "YOUR TURN" → slow), app card, outro.
   - Target 2:30–3:00. Hook narration ≤ 3 lines.
2. **Write `config.json`**: labels, hook title/sub/chips, `sections`, `wall_words` (≈40 topic words), `app`, `outro`, `clips` (`"id": ["en"|"zh", text, optional rate]`). Fixed clip ids the engine expects: `h1 h2 h3` (hook), app clips (see "App section rules"), `o1…o5` (outro: "Your turn!" / question + "comment your answer in pinyin" / more words are in the app's beginner word books / follow / zh 再见！). Episodes so far: `ep01-zero-to-chinese`, `ep02-order-food` — copy the closer one.
3. **Write `episode.py`**: scene functions + the `beat(...)` list (see ep02 for every pattern: `make_splash`, `make_quiz`, `make_word`, `e_app`, endcard). Scene coords are card-local (1420×770); reveal items at `B.st[k]` (start of clip k) so visuals land on the words.
4. **Audio**: `"$KIT/.venv/bin/python" "$KIT/gen_audio.py" <ep>` (only changed clips regenerate). If `.venv` is missing: `python3 -m venv "$KIT/.venv" && "$KIT/.venv/bin/pip" install edge-tts`. Needs network → run with sandbox disabled.
5. **Check**: `python3 "$KIT/engine.py" <ep> info` (timeline) then `still <t> ...` for every section; look at the PNGs in `work/<ep>/stills/` and fix overflow/overlap before the full render.
6. **Render** (background, ~6 min, 12 processes): `python3 "$KIT/mix.py" <ep> && python3 "$KIT/engine.py" <ep> all && python3 "$KIT/engine.py" <ep> mux`.
7. **Review with Haiku 5.5** (chairman rule 2026-12-06, saves tokens): `python3 "$KIT/engine.py" <ep> review` → `work/<ep>/review/sheet*.jpg` + `narration.txt`. Spawn an Agent with `model: haiku`, give it those paths and the checklist: cut-off/overlapping text, wrong pinyin/tones/meanings, visuals not matching narration, broken glyphs, wrong logo/name, CTA rules below. **Verify every finding on the actual frame before fixing** — Haiku gives false positives (e.g. it claimed a badge was clipped when it was not).
8. Fix → re-render → send the file (SendUserFile) and report in plain Chinese: what's in it, what was checked, what wasn't (I never watch the full video — say so).

## Style rules (learned from the chairman's corrections)
- **Word wall = the reference's behaviour, measured frame by frame**: tiles light up ONCE, softly, one after another during ~0–1.3 s, stay lit, the whole wall dims at ~2.6 s and is **static for the rest of the video**. Never re-flash tiles, no white impact flash, no screen shake; sparkles only in the first ~2.5 s; title shine passes once. (Engine: `wall()`, `T_DIM`.)
- Hook: red badge + gold Georgia title, subtitle line, 3 chips, then "Grab a pen. Ready?" 3-2-1. Section title pages reuse the dim static wall.
- Lesson cards: cream card, red tag top-left, cat mascot bottom-left, progress bar + timer on top, English subtitles at the bottom. Hanzi big, pinyin blue, meaning red. Emoji (Apple Color Emoji) for food/objects.
- Voices: English narrator `en-US-AndrewNeural`, Chinese demo `zh-CN-XiaoxiaoNeural` (natural, free). Never macOS `say` (robotic — chairman rejected it).
- Quiz: both options use the same font size; answer text split into main line + "B = …" note so nothing hits the card edge.
- Subtitles: show "HSK" (TTS text may be "H S K").

## App section rules (chairman 2026-12-06)
- On video the app is **"Learn Chinese & Mandarin"** (its App Store display name; subtitle "Speak, Read, Words & Grammar"). Never show "Zhongwen" text or the Zhongwen wordmark logo. Icon = `产品介绍素材/Zhongwen-icon-1024.png` (dark, cream frame + red bookmark).
- The app is new, so name search may not surface it: always end the app part with the **App Store search demo** (`render_search`, copied from `产品介绍素材/如何在App-Store搜到我们.png`): type the name, show the result card, circle the icon, "Look for the dark icon with the red bookmark".
- Show the real app, not claims: `render_appshow` puts **real screenshots** (`design-v4/store-screenshots/2026-11-27/raw/*.png`, 1320×2868) in phone frames; the front phone switches as each feature is spoken. Never fake UI.
- Features only: word books, grammar, real-life dialogues, graded reading, "from your first word to HSK". **Never** say no account / offline / free trial / AI teacher / daily streak / lesson counts.
- Clip ids: `a1` intro, `a2a–a2d` one per feature, `a2e` tagline, `a3a` "Open the App Store and search:", `a3b` name, `a3c` "Look for the dark icon with the red bookmark." Beats (in episode.py, late-bound):
  `beat("custom", [...a1..a2e], None, render=lambda B, lt: render_appshow(B, lt), sect=APP_SECT, gap=0.3, pad=1.0)` and the same with `render_search` for `a3a–a3c`.

## Platform-safety rules for the call to action (checked 2026-12-06)
- YouTube spam policy lists "offering rewards in exchange for likes, views, or subscribers" as engagement manipulation; fake-engagement policy bans content that "solely exists to incentivize viewers for engagement". TikTok: content that manipulates people into inflating likes/follows "isn't eligible for the FYF" (For You feed). Both still allow simply asking viewers to comment.
- So: **never tie a gift/free resource to commenting** ("comment X and we'll send you…", "FREE gift", giveaway). Allowed: a lesson question ("How do you say: I want tea? Comment your answer in pinyin"), "comment your score", "follow for lesson N", "more in the app".
- Don't promise anything that isn't delivered; don't ask for personal info.
- Keyword/answers must be typeable by English speakers (pinyin or English, not 汉字).

## Environment pitfalls (this Mac)
- ffmpeg here has **no `drawtext`** → label frames with PIL (engine already does).
- `say` and edge-tts fail inside the Bash sandbox (speech service / network) → run with sandbox disabled.
- Long renders: run in background (`run_in_background`), never sleep-poll.
- `rm -rf` on dirs is blocked by a safety check → write to new folder names instead of deleting.
- Emoji: `ImageFont.truetype("/System/Library/Fonts/Apple Color Emoji.ttc", 160)` + `embedded_color=True`, then scale.

## Covers / thumbnails (chairman-approved 2026-12-06 — do this for every episode, after the video is final)
Script: `kit/covers/make_thumbs.py <outdir>` (+ `thumb_base.py` for the shocked cat). Add the new episode to its `EPS` dict (tag, l1, l2, bar, hz, py, mean, cat, food) → it writes `epNN_youtube_1280x720.png`, `epNN_tiktok_reels_1080x1920.png`, `epNN_instagram_grid_1080x1440.png`, `epNN_preview_360.png`. Output goes to `.../tiktok-lessons/covers/`.

**Process: write the title FIRST, then draw (the chairman was angry when I skipped this).**
1. Read `~/.claude/skills/dbs-xhs-title/SKILL.md` (75 formulas; use #1 反常识, #7/#8 专家不告诉你, #11 太晚知道, #22/#24 圈人群, #35 X 时间内结果, #46 我差一点…, #54 停止 X) and `dbs-hook`. Write 4–5 candidate titles for THIS episode's own pain/emotion, each tagged with its formula number, run the 张力检查 (≥2 of: contrast, number, suspense, conflict, result promise), pick one and show the table to the chairman. Each episode needs its own emotion: EP01 = "不服" (Chinese isn't hard → shocked cat), EP02 = restaurant panic (stop pointing at the menu → hungry drooling cat).
2. The cover must say three things at a glance: **it is Chinese**, **who it's for** (FOR BEGINNERS / TRAVELING TO CHINA?), **why click** (conflict/curiosity). A lone hanzi is not enough.

**Template = MrBeast-style, simple (the chairman rejected every "busy" version):** background = one red→orange gradient. Left: ONE huge emotional cat face (shocked / hungry), glow behind it. Right: ONE left-aligned column, top→bottom: yellow tag → 2-line Impact headline fitted to the same width (line 1 yellow, line 2 white, thick black stroke) → black hook bar (yellow + white text) → white proof card (hanzi + pinyin + `= MEANING`). No arrows, ✓/✗, scattered words, stars or small print. Vertical: tag, headline, then cat (left) + proof card (right), hook bar last, all inside y 240–1680 so the 1080×1440 grid crop and TikTok's bottom UI never cut anything.
- Sizes: YouTube 1280×720 (<2 MB, bottom-right ~220×80 is covered by the duration badge). TikTok & IG Reels 1080×1920 (same file; TikTok has no separate cover upload in most sources → if upload isn't possible, put the cover as the video's first frame). IG grid = center 3:4 crop of the vertical.
- All text is rendered with real fonts (Impact, Hiragino Sans GB, Arial Unicode) — never AI-generated text (hanzi/pinyin get drawn wrong). Emoji via Apple Color Emoji 160 → resize.
- Always eyeball the 360×202 preview. No FREE, no gift wording, no old brand name.

**Using Codex for covers (lesson):** the first Codex run at max reasoning produced nothing for ~10 min and was stopped; with `-c model_reasoning_effort="medium"` and shortcuts written into the prompt it delivered in ~4 min. But Codex's layouts came out busy and patching on top made it worse. Best: write the title + exact layout coordinates myself (the template above), or have Codex only render a fully specified layout; check every image myself.
