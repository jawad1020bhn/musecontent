import math
import wave
from pathlib import Path
import numpy as np

OUT = Path("videos/2026/2026-12-28_ww3-possibility-reel_001/05-assets/used/audio/ww3_score_30s.wav")
OUT.parent.mkdir(parents=True, exist_ok=True)

SR = 48000
DUR = 30.0
N = int(SR * DUR)
t = np.linspace(0, DUR, N, endpoint=False)

rng = np.random.default_rng(42)

# 1. Dark ambient sub-drone (D1=36.7Hz, A1=55Hz, D2=73.4Hz) with slow swell
drone = (
    0.22 * np.sin(2 * np.pi * 36.71 * t)
    + 0.14 * np.sin(2 * np.pi * 55.00 * t + 0.3 * np.sin(2 * np.pi * 0.18 * t))
    + 0.08 * np.sin(2 * np.pi * 73.42 * t)
)
swell = 0.55 + 0.45 * np.clip(t / 24.0, 0.0, 1.0)
audio = drone * swell

# 2. Rhythmic tension heartbeat pulse (1 Hz -> accelerates slightly in final act)
pulse = np.zeros(N)
beat_times = list(np.arange(0.0, 16.0, 1.0)) + list(np.arange(16.0, 26.0, 0.75)) + list(np.arange(26.0, 29.8, 0.5))
for bt in beat_times:
    i0 = int(bt * SR)
    length = int(0.28 * SR)
    i1 = min(N, i0 + length)
    if i0 < N:
        dt = np.arange(i1 - i0) / SR
        freq = 58.0 * np.exp(-dt * 9.0) + 34.0
        env = np.exp(-dt * 12.0)
        pulse[i0:i1] += 0.34 * np.sin(2 * np.pi * freq * dt) * env
audio += pulse

# 3. Scene transition sub-booms + filtered whooshes
cuts = [0.0, 5.0, 10.0, 16.0, 21.0, 26.0]
for ct in cuts:
    # Sub boom
    i0 = int(ct * SR)
    length = int(0.85 * SR)
    i1 = min(N, i0 + length)
    if i0 < N:
        dt = np.arange(i1 - i0) / SR
        f = 95.0 * np.exp(-dt * 5.0) + 30.0
        audio[i0:i1] += 0.48 * np.sin(2 * np.pi * f * dt) * np.exp(-dt * 4.5)
    # Pre-cut noise whoosh (0.45s before cut)
    if ct >= 0.5:
        w0 = int((ct - 0.45) * SR)
        w1 = int(ct * SR)
        wn = w1 - w0
        noise = rng.normal(0, 1, wn)
        # simple moving average smoothing for warm sweep feel
        kernel = np.ones(24) / 24.0
        noise = np.convolve(noise, kernel, mode="same")
        ramp = np.linspace(0.0, 1.0, wn) ** 2.2
        audio[w0:w1] += 0.22 * noise * ramp

# 4. Crisp Doomsday Clock ticks during scene 4 (16.0 - 21.0s)
for tk in np.arange(16.25, 20.9, 0.5):
    i0 = int(tk * SR)
    length = int(0.06 * SR)
    i1 = min(N, i0 + length)
    if i0 < N:
        dt = np.arange(i1 - i0) / SR
        tick = np.sin(2 * np.pi * 2400 * dt) * np.exp(-dt * 85.0)
        audio[i0:i1] += 0.28 * tick

# 5. Radar pings for flashpoints scene (21.5s, 23.0s, 24.5s)
for pt in (21.5, 23.0, 24.5):
    i0 = int(pt * SR)
    length = int(0.45 * SR)
    i1 = min(N, i0 + length)
    if i0 < N:
        dt = np.arange(i1 - i0) / SR
        ping = np.sin(2 * np.pi * 1180 * dt) * np.exp(-dt * 8.5)
        audio[i0:i1] += 0.18 * ping

# 6. Fade in / out + normalize safely to -1 dBFS
fade_in = int(0.25 * SR)
fade_out = int(1.2 * SR)
audio[:fade_in] *= np.linspace(0, 1, fade_in)
audio[-fade_out:] *= np.linspace(1, 0, fade_out)

peak = np.max(np.abs(audio))
if peak > 0:
    audio = audio / peak * 0.88

stereo = np.stack([audio, audio * 0.98], axis=1)
pcm = (stereo * 32767).astype(np.int16)

with wave.open(str(OUT), "wb") as wf:
    wf.setnchannels(2)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes(pcm.tobytes())

print(f"WROTE {OUT} ({DUR}s, {SR}Hz stereo, {OUT.stat().st_size // 1024} KB)")
