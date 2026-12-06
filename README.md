# zhongwen-lesson-video

Claude Code skill + render kit for the "Learn Chinese & Mandarin" TikTok/YouTube lesson videos
(horizontal 1920×1080, English-speaking beginners, word-wall hook → lesson cards → quiz → say-it drill → app showcase → App Store search demo → comment question).

- `skill/SKILL.md` — the skill (install: copy to `~/.claude/skills/zhongwen-lesson-video/SKILL.md`)
- `kit/` — `engine.py` (PIL → ffmpeg renderer), `gen_audio.py` (free Edge neural TTS), `mix.py`, `sfx/`
- `episodes/epNN-*/` — one folder per episode: `config.json` (labels, narration clips, app & outro text) + `episode.py` (scenes + beat list)

Quick start (paths in configs point to the author's Mac; edit `workdir`, `output`, `music`, app asset paths):

```bash
python3 -m venv kit/.venv && kit/.venv/bin/pip install edge-tts pillow numpy
kit/.venv/bin/python kit/gen_audio.py episodes/ep02-order-food
python3 kit/engine.py episodes/ep02-order-food info
python3 kit/mix.py episodes/ep02-order-food && python3 kit/engine.py episodes/ep02-order-food all && python3 kit/engine.py episodes/ep02-order-food mux
```

Not included: background music / reference videos (third-party), app screenshots and icon (in the app project), rendered outputs.
