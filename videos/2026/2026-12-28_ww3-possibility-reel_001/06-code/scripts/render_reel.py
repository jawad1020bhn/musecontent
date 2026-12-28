import json
import math
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
SCRIPT_PATH = ROOT / "03-script" / "ww3-possibility-reel_script_v001.json"
OUT_FINAL = ROOT / "07-renders" / "final" / "ww3-possibility-reel_final_v001.mp4"
OUT_PUBLISH = ROOT / "09-publish" / "final.mp4"
OUT_COVER = ROOT / "09-publish" / "cover.jpg"
OUT_SHEET = ROOT / "08-qa" / "contact-sheet.png"

W, H = 1080, 1920
FPS = 30

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

ACCENTS = [
    (255, 59, 48),   # Crimson
    (255, 69, 58),   # Alert red
    (255, 159, 10),  # Amber
    (255, 59, 48),   # Crimson
    (255, 149, 0),   # Orange
    (90, 200, 250),  # Steel blue
]

def ease_out_cubic(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 1.0 - (1.0 - t) ** 3

def draw_background(draw: ImageDraw.ImageDraw, t_global: float, accent):
    # Subtle grid
    grid_step = 90
    grid_col = (22, 30, 44)
    for x in range(0, W, grid_step):
        draw.line([(x, 0), (x, H)], fill=grid_col, width=1)
    for y in range(0, H, grid_step):
        draw.line([(0, y), (W, y)], fill=grid_col, width=1)

    # Radar rings centered mid-screen
    cx, cy = W // 2, H // 2 - 40
    pulse = (t_global * 0.45) % 1.0
    for i in range(4):
        r = 160 + i * 150
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(30, 42, 60), width=2)
    rp = int(120 + pulse * 680)
    alpha_scale = max(0.0, 1.0 - pulse)
    rc = tuple(int(14 + (accent[k] - 14) * 0.45 * alpha_scale) for k in range(3))
    draw.ellipse([cx - rp, cy - rp, cx + rp, cy + rp], outline=rc, width=3)

    # Moving horizontal scanline
    sy = int((t_global * 260) % H)
    draw.line([(0, sy), (W, sy)], fill=tuple(int(accent[k] * 0.25) for k in range(3)), width=2)

    # Corner tactical brackets
    m = 56
    bl = 52
    bc = (accent[0], accent[1], accent[2])
    for (x1, y1, dx, dy) in [(m, m, 1, 1), (W - m, m, -1, 1), (m, H - m, 1, -1), (W - m, H - m, -1, -1)]:
        draw.line([(x1, y1), (x1 + dx * bl, y1)], fill=bc, width=4)
        draw.line([(x1, y1), (x1, y1 + dy * bl)], fill=bc, width=4)

def render_frame(scene: dict, scene_idx: int, t_local: float, t_global: float, total_dur: float, fonts) -> Image.Image:
    f_tag, f_head, f_sub, f_small = fonts
    accent = ACCENTS[scene_idx % len(ACCENTS)]
    img = Image.new("RGB", (W, H), (9, 12, 18))
    draw = ImageDraw.Draw(img)

    draw_background(draw, t_global, accent)

    dur = scene["end"] - scene["start"]
    enter = ease_out_cubic(t_local / 0.55)
    exit_t = 1.0 if t_local < dur - 0.35 else max(0.0, (dur - t_local) / 0.35)
    vis = enter * exit_t

    # Top header line
    draw.text((84, 110), "GLOBAL RISK BRIEF  //  NO AUDIO", font=f_small, fill=(130, 145, 168))
    draw.text((W - 220, 110), f"{scene_idx + 1:02d} / 06", font=f_small, fill=accent)

    # Tag pill
    tag = scene["tag"]
    tb = draw.textbbox((0, 0), tag, font=f_tag)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    px, py = 84, 590 + int((1.0 - enter) * 24)
    draw.rectangle([px, py, px + tw + 44, py + th + 24], fill=accent)
    draw.text((px + 22, py + 10), tag, font=f_tag, fill=(9, 12, 18))

    # Headline
    head_y = 700 + int((1.0 - enter) * 48)
    head_col = tuple(int(9 + (245 - 9) * vis) for _ in range(3))
    draw.multiline_text((84, head_y), scene["headline"], font=f_head, fill=head_col, spacing=22)

    # Animated accent bar
    bar_w = int(912 * ease_out_cubic(max(0.0, (t_local - 0.15) / 0.5)))
    bar_y = 1190
    draw.rectangle([84, bar_y, 84 + bar_w, bar_y + 8], fill=accent)

    # Subtitle
    sub_y = 1240 + int((1.0 - enter) * 24)
    sub_col = tuple(int(12 + (195 - 12) * vis) for _ in range(3))
    draw.text((84, sub_y), scene["sub"], font=f_sub, fill=sub_col)

    # Bottom progress bar
    prog = max(0.0, min(1.0, t_global / total_dur))
    draw.rectangle([84, H - 140, W - 84, H - 128], fill=(32, 40, 56))
    draw.rectangle([84, H - 140, 84 + int((W - 168) * prog), H - 128], fill=accent)
    draw.text((84, H - 190), f"T+{t_global:04.1f}s", font=f_small, fill=(130, 145, 168))
    draw.text((W - 310, H - 190), "WW3 SCENARIO CHECK", font=f_small, fill=(130, 145, 168))

    return img

def main():
    script = json.loads(SCRIPT_PATH.read_text(encoding="utf-8"))
    scenes = script["scenes"]
    total_dur = float(script["duration_sec"])
    total_frames = int(total_dur * FPS)

    fonts = (
        ImageFont.truetype(FONT_MONO, 34),
        ImageFont.truetype(FONT_BOLD, 98),
        ImageFont.truetype(FONT_REG, 40),
        ImageFont.truetype(FONT_MONO, 26),
    )

    OUT_FINAL.parent.mkdir(parents=True, exist_ok=True)
    OUT_PUBLISH.parent.mkdir(parents=True, exist_ok=True)
    OUT_SHEET.parent.mkdir(parents=True, exist_ok=True)

    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{W}x{H}", "-pix_fmt", "rgb24", "-r", str(FPS),
        "-i", "-",
        "-an",
        "-c:v", "libx264", "-preset", "medium", "-crf", "20",
        "-pix_fmt", "yuv420p", "-movflags", "+faststart",
        str(OUT_FINAL),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    samples = []
    sample_times = [s["start"] + 1.5 for s in scenes]
    sample_idx = 0

    for f in range(total_frames):
        t = f / FPS
        s_idx = next((i for i, s in enumerate(scenes) if s["start"] <= t < s["end"]), len(scenes) - 1)
        scene = scenes[s_idx]
        frame = render_frame(scene, s_idx, t - scene["start"], t, total_dur, fonts)
        proc.stdin.write(frame.tobytes())

        if sample_idx < len(sample_times) and t >= sample_times[sample_idx]:
            samples.append(frame.copy())
            if sample_idx == 0:
                frame.save(OUT_COVER, quality=92)
            sample_idx += 1

    proc.stdin.close()
    ret = proc.wait()
    if ret != 0:
        raise RuntimeError(f"ffmpeg failed with exit code {ret}")

    # Copy to 09-publish/final.mp4
    OUT_PUBLISH.write_bytes(OUT_FINAL.read_bytes())

    # Contact sheet (3x2 grid)
    tw, th = 360, 640
    sheet = Image.new("RGB", (tw * 3, th * 2), (10, 12, 16))
    for i, im in enumerate(samples[:6]):
        r, c = divmod(i, 3)
        sheet.paste(im.resize((tw, th), Image.Resampling.LANCZOS), (c * tw, r * th))
    sheet.save(OUT_SHEET)

    print(f"Rendered {OUT_FINAL} ({total_frames} frames, {total_dur}s)")
    print(f"Saved cover: {OUT_COVER}")
    print(f"Saved QA contact sheet: {OUT_SHEET}")

if __name__ == "__main__":
    main()
