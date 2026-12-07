"""Mesure le tempo (BPM) et la phase (premier temps, en s) d'une musique, pour caler les coupes sur les temps.
Usage : python3 tempo.py musique.mp3 [bpm_min bpm_max]
Méthode : enveloppe d'énergie (attaques), autocorrélation pour le BPM approché, puis recherche fine BPM + phase
qui maximise l'énergie des attaques tombant sur la grille. Affiche aussi les débuts de phrase (tous les 32 temps)."""
import subprocess, sys
import numpy as np

src = sys.argv[1]
lo, hi = (float(sys.argv[2]), float(sys.argv[3])) if len(sys.argv) > 3 else (80.0, 170.0)
SR, HOP = 22050, 256
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                     capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.float32)
dur = len(x) / SR
n = len(x) // HOP
e = np.sqrt((x[:n * HOP].reshape(n, HOP) ** 2).mean(1))
onset = np.maximum(0, np.diff(np.log(e + 1e-6), prepend=0))
onset -= onset.mean()
fps = SR / HOP

# 1) BPM approché par autocorrélation
ac = np.correlate(onset, onset, "full")[n - 1:]
lags = np.arange(len(ac)) / fps
ok = (lags > 60 / hi) & (lags < 60 / lo)
bpm0 = 60 / lags[ok][np.argmax(ac[ok])]

# 2) recherche fine BPM + phase
t = np.arange(n) / fps
best = (-1, bpm0, 0)
for bpm in np.arange(bpm0 - 2, bpm0 + 2, 0.05):
    period = 60 / bpm
    for ph in np.arange(0, period, 0.01):
        idx = ((np.arange(ph, dur, period)) * fps).astype(int)
        idx = idx[idx < n]
        s = onset[idx].sum()
        if s > best[0]:
            best = (s, bpm, ph)
_, bpm, ph = best
beat = 60 / bpm
print(f"BPM {bpm:.1f}  phase {ph:.2f} s  temps {beat:.4f} s  durée {dur:.1f} s  ({int((dur - ph) / beat)} temps)")
print("débuts de phrase (32 temps) :", ", ".join(f"{k} ({ph + k * beat:.1f} s)" for k in range(0, int((dur - ph) / beat), 32)))
