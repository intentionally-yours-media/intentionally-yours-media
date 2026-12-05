"""Beat-synced story and reel videos. Stories: pop in over 0.45 s, punch at the drop (bar 1), pulse each beat.
Reels: cuts land on beats, punch on each cut, pulse each beat."""
import math, subprocess, sys
from PIL import Image
B = "/home/claude/build"
MUSIC = "/home/claude/intentionally-yours-media/music"
TRACKS = {"02": ("IY_02_Momentum_128bpm.mp3", 128), "03": ("IY_03_ClearPath_118bpm.mp3", 118),
          "04": ("IY_04_DailyNumber_122bpm.mp3", 122), "05": ("IY_05_GoldenHour_112bpm.mp3", 112),
          "06": ("IY_06_Breakthrough_126bpm.mp3", 126), "07": ("IY_07_Forward_120bpm.mp3", 120),
          "08": ("IY_08_BigYear_125bpm.mp3", 125)}
FPS, W, H = 30, 1080, 1920

def place(img, s, bg, alpha=1.0):
    w, h = int(W * s), int(H * s)
    im = img.resize((w, h), Image.BILINEAR)
    if s >= 1:
        x, y = (w - W) // 2, (h - H) // 2
        out = im.crop((x, y, x + W, y + H))
    else:
        out = Image.new("RGB", (W, H), bg); out.paste(im, ((W - w) // 2, (H - h) // 2))
    if alpha < 1:
        out = Image.blend(Image.new("RGB", (W, H), bg), out, alpha)
    return out

def encode(frames_fn, n, track, out, dur):
    f, bpm = TRACKS[track]
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-i", f"{MUSIC}/{f}",
                          "-filter_complex", f"[1:a]atrim=0:{dur},afade=t=out:st={dur-0.6}:d=0.6[a]",
                          "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", "-t", str(dur), out],
                         stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frames_fn(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    assert p.returncode == 0, out

def pulse(t, beat, start):
    if t < start: return 0.0
    k = (t - start) % beat
    return 0.012 * math.exp(-k / 0.11)

def story(png, track, out, dur=8.25):
    img = Image.open(png).convert("RGB"); bg = img.getpixel((4, 4))
    beat = 60 / TRACKS[track][1]; drop = 4 * beat
    def fr(t):
        if t < 0.45:
            e = 1 - (1 - t / 0.45) ** 3
            return place(img, 0.9 + 0.1 * e, bg, e)
        s = 1.0
        if t >= drop:
            s = 1.02 + 0.035 * math.exp(-(t - drop) / 0.18) + pulse(t, beat, drop + beat)
        return place(img, s, bg)
    encode(fr, int(dur * FPS), track, out, dur)

def reel(pngs_beats, track, out, tail=1.0):
    """pngs_beats: list of (png, beats). First card should be 4 beats so the first cut lands on the drop."""
    beat = 60 / TRACKS[track][1]
    imgs = [(Image.open(p).convert("RGB"), b) for p, b in pngs_beats]
    starts, t = [], 0.0
    for _, b in imgs: starts.append(t); t += b * beat
    dur = round(t + tail, 2)
    bg = imgs[0][0].getpixel((4, 4))
    def fr(t):
        i = max(k for k, s0 in enumerate(starts) if t >= s0 - 1e-9)
        img, _ = imgs[i]; dt = t - starts[i]
        if i == 0 and t < 0.45:
            e = 1 - (1 - t / 0.45) ** 3
            return place(img, 0.9 + 0.1 * e, bg, e)
        s = 1.0 + (0.04 * math.exp(-dt / 0.16) if i > 0 else 0) + pulse(t, beat, 4 * beat)
        return place(img, s, img.getpixel((4, 4)))
    encode(fr, int(dur * FPS), track, out, dur)
    return dur

if __name__ == "__main__":
    F = f"{B}/out/frames/"; O = f"{B}/out/video/"
    which = sys.argv[1:]
    STORIES = {"S10": "07", "S12": "05", "S13": "02", "S16": "05", "S17": "08", "S19": "03", "S20": "08"}
    REELS = {
        "R4": ("02", [("R4_1", 4), ("R4_2", 4), ("R4_3", 4), ("R4_4", 4), ("R4_5", 4), ("R4_6", 6)]),
        "R5": ("03", [("R5_0", 4)] + [(f"R5_{i}", 4) for i in range(1, 6)] + [("R5_6", 6)]),
        "R6": ("04", [("R6_1", 4), ("R6_2", 4), ("R6_3", 2), ("R6_4", 2), ("R6_5", 4), ("R6_6", 8)]),
        "R7": ("05", [("R7_0", 4)] + [(f"R7_{i}", 2) for i in range(1, 7)] + [("R7_7", 8)]),
        "R8": ("06", [("R8_0", 4)] + [(f"R8_{i}", 2) for i in range(1, 10)] + [("R8_10", 6)]),
        "R9": ("07", [("R9_1", 4), ("R9_2", 4), ("R9_3", 4), ("R9_4", 4), ("R9_5", 8)]),
    }
    names = {"S10": "S10_plan_your_week", "S12": "S12_three_questions", "S13": "S13_gift", "S16": "S16_rest",
             "S17": "S17_six_days", "S19": "S19_your_word", "S20": "S20_page_one",
             "R4": "R4_countdown", "R5": "R5_ceo_meeting", "R6": "R6_daily_number", "R7": "R7_what_a_10",
             "R8": "R8_pick_your_word", "R9": "R9_first_week"}
    for k, tr in STORIES.items():
        if which and k not in which: continue
        story(F + k + ".png", tr, O + names[k] + ".mp4"); print(k, "done")
    for k, (tr, seq) in REELS.items():
        if which and k not in which: continue
        d = reel([(F + p + ".png", b) for p, b in seq], tr, O + names[k] + ".mp4"); print(k, d)
