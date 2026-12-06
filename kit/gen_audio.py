# Generate narration clips for an episode with free Microsoft Edge neural voices (edge-tts).
# Usage:  <kit>/.venv/bin/python gen_audio.py <episode_dir>
# Only clips that are new or whose text/rate changed are regenerated.
import asyncio, json, os, subprocess, sys
import edge_tts
EP = os.path.abspath(sys.argv[1]); CFG = json.load(open(os.path.join(EP, "config.json")))
AUD = os.path.join(os.path.expanduser(CFG["workdir"]), "audio"); os.makedirs(AUD, exist_ok=True)
VOICE = {"en": CFG.get("voice_en", "en-US-AndrewNeural"), "zh": CFG.get("voice_zh", "zh-CN-XiaoxiaoNeural")}
DEF_RATE = {"en": "+4%", "zh": "-10%"}
old = json.load(open(os.path.join(AUD, "dur.json"))) if os.path.exists(os.path.join(AUD, "dur.json")) else {"dur": {}, "text": {}, "key": {}}
async def one(sem, i, lang, text, rate):
    async with sem:
        mp3, wav = os.path.join(AUD, i + ".mp3"), os.path.join(AUD, i + ".wav")
        await edge_tts.Communicate(text, VOICE[lang], rate=rate).save(mp3)
        trim = "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-af", trim, "-ar", "44100", "-ac", "2", wav], check=True)
async def main():
    sem = asyncio.Semaphore(6); todo = []
    for i, spec in CFG["clips"].items():
        lang, text = spec[0], spec[1]; rate = spec[2] if len(spec) > 2 else DEF_RATE[lang]; key = f"{VOICE[lang]}|{rate}|{text}"
        if old.get("key", {}).get(i) != key or not os.path.exists(os.path.join(AUD, i + ".wav")): todo.append((i, lang, text, rate))
    await asyncio.gather(*[one(sem, *t) for t in todo])
    dur, txt, keys = {}, {}, {}
    for i, spec in CFG["clips"].items():
        o = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(AUD, i + ".wav")], capture_output=True, text=True).stdout
        lang = spec[0]; rate = spec[2] if len(spec) > 2 else DEF_RATE[lang]
        dur[i] = float(o); txt[i] = spec[1]; keys[i] = f"{VOICE[lang]}|{rate}|{spec[1]}"
    json.dump({"dur": dur, "text": txt, "key": keys}, open(os.path.join(AUD, "dur.json"), "w"), ensure_ascii=False)
    print(f"{len(todo)} regenerated, {len(dur)} clips, speech {sum(dur.values()):.1f}s")
asyncio.run(main())
