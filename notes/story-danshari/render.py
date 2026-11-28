"""Build a 9:16 Instagram-story video from a room-tour clip with timed captions.
usage: python3 -I render.py INPUT OVERLAY_DIR OUTPUT [PLAYBACK_RATE]
PLAYBACK_RATE: 1.0 = normal, 0.8 = a little slow (default), 2.0 = fast-forward"""
import json, subprocess, sys

inp, ov, out = sys.argv[1], sys.argv[2], sys.argv[3]
RATE = float(sys.argv[4]) if len(sys.argv) > 4 else 0.8   # playback rate (slow-ish by default)
FINALE = 3.5      # freeze-frame with the big title

p = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", inp],
                              capture_output=True, text=True, check=True).stdout)
v = next(s for s in p["streams"] if s["codec_type"] == "video")
has_audio = any(s["codec_type"] == "audio" for s in p["streams"])
dur = float(p["format"]["duration"])
w, h = int(v["width"]), int(v["height"])
rot = 0
for sd in v.get("side_data_list", []):
    if "rotation" in sd:
        rot = abs(int(sd["rotation"])) % 180
if rot == 90:
    w, h = h, w

speed = RATE
main = dur / speed
total = main + FINALE
keep_audio = has_audio and 0.5 <= speed <= 2.0   # atempo keeps the pitch natural in this range
print(f"input {w}x{h} {dur:.1f}s -> rate x{speed:.2f}, main {main:.1f}s, total {total:.1f}s, audio={'keep' if keep_audio else 'silent'}")
if total > 60:
    print("note: longer than 60s; Instagram will split it into several story cards")

# frame the clip into 1080x1920
if w > h * 0.85:   # landscape / square-ish: blurred fill behind, sharp clip fitted to width (3:4 portrait gets cropped to fill)
    frame = (f"[0:v]setpts=PTS/{speed},fps=30,split[a][b];"
             "[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:5,eq=brightness=-0.08[bg];"
             "[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2[base0];")
else:
    frame = (f"[0:v]setpts=PTS/{speed},fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920[base0];")

t1, t2, t3 = 0.2, main * 0.34, main * 0.64
fc = frame + (
    f"[base0]tpad=stop_mode=clone:stop_duration={FINALE},format=yuv420p[base1];"
    # dim the frozen last frame for the finale
    f"[base1]drawbox=x=0:y=0:w=iw:h=ih:color=black@0.45:t=fill:enable='gte(t,{main:.3f})'[base];"
)
caps = [("t1", t1, t2), ("t2", t2, t3), ("t3", t3, main), ("t4", main, total), ("badge", 0, total)]
inputs = []
for i, (name, a, b) in enumerate(caps, start=1):
    inputs += ["-loop", "1", "-t", f"{total:.3f}", "-i", f"{ov}/{name}.png"]
    fade = "" if name == "badge" else f",fade=t=in:st={a:.3f}:d=0.3:alpha=1"
    fc += f"[{i}:v]format=rgba{fade}[o{i}];"
prev = "base"
for i, (name, a, b) in enumerate(caps, start=1):
    tag = f"v{i}"
    fc += f"[{prev}][o{i}]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[{tag}];"
    prev = tag
fc = fc.rstrip(";")

cmd = ["ffmpeg", "-y", "-v", "error", "-i", inp] + inputs
if keep_audio:
    fc += f";[0:a]atempo={speed},apad=pad_dur={FINALE}[aout]"
    amap = ["-map", "[aout]"]
else:
    cmd += ["-f", "lavfi", "-t", f"{total:.3f}", "-i", "anullsrc=r=44100:cl=stereo"]
    amap = ["-map", f"{len(caps)+1}:a"]
cmd += ["-filter_complex", fc, "-map", f"[{prev}]"] + amap + [
    "-t", f"{total:.3f}", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-r", "30",
    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out]
subprocess.run(cmd, check=True)
print("wrote", out)
