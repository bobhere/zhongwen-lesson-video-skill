# Mix narration + sfx + background music for an episode.  Usage: python3 mix.py <episode_dir>
import os, sys, subprocess
os.environ["ZW_EP"] = os.path.abspath(sys.argv[1]); sys.argv = sys.argv[:2]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E
M = os.path.expanduser(E.CFG["music"]); TOTAL = E.TOTAL
hook_end = E.BEATS[2].t0 + E.BEATS[2].dur          # music louder during the hook
cmd = ["ffmpeg", "-v", "error", "-y"] + ["-i", M] * 3
fl = ["[0:a][1:a]acrossfade=d=3[x1];[x1][2:a]acrossfade=d=3[mm]",
      f"[mm]atrim=0:{TOTAL},volume='if(lt(t,{hook_end:.2f}),0.42,0.2)':eval=frame,afade=t=in:d=0.5,afade=t=out:st={TOTAL-3}:d=3[m]"]
labs = ["[m]"]; k = 3
def add(f, t, vol):
    global k
    cmd.extend(["-i", f]); ms = int(t * 1000); fl.append(f"[{k}:a]adelay={ms}|{ms},volume={vol}[s{k}]"); labs.append(f"[s{k}]"); k += 1
SFX = os.path.join(E.KIT, "sfx")
for B in E.BEATS:
    for i, c in enumerate(B.clips): add(os.path.join(E.AUD, c + ".wav"), B.t0 + B.st[i], 1.45)
    for lt, name in B.sfx: add(os.path.join(SFX, name + ".wav"), B.t0 + lt, {"tick": 0.5, "ding": 0.5, "boom": 0.9}[name])
out = os.path.join(E.WORK, "mix.wav")
cmd += ["-filter_complex", ";".join(fl) + ";" + "".join(labs) + f"amix=inputs={len(labs)}:normalize=0:duration=first,alimiter=limit=0.95[a]", "-map", "[a]", "-t", str(TOTAL), out]
subprocess.run(cmd, check=True); print("mix", out, round(TOTAL, 1), "s")
