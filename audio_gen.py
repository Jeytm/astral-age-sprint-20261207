"""Astral Age Sprint — original synth-pad soundtrack generator.

Synthesizes 60 seconds of original ambient New Age music from scratch:
slow-attack chord pads (Am9 - Fmaj7 - Cmaj7 - Gadd9), a gentle pentatonic
sparkle arpeggio, and a soft sub drone. No samples, no borrowed audio.
Output: audio.wav (44.1 kHz stereo, 16-bit PCM).
"""
import numpy as np

SR = 44100
DUR = 60.0
N = int(SR * DUR)
t = np.arange(N) / SR

# --- chord pads: one 15 s chord per quarter, slow attack/release ---
CHORDS = [
    [110.00, 164.81, 196.00, 246.94, 261.63],   # Am9
    [87.31, 110.00, 130.81, 164.81, 220.00],    # Fmaj7
    [130.81, 164.81, 196.00, 246.94, 329.63],   # Cmaj7
    [98.00, 123.47, 146.83, 220.00, 246.94],    # Gadd9
]

pad = np.zeros(N)
for ci, freqs in enumerate(CHORDS):
    start = int(ci * 15 * SR)
    end = min(N, int((ci + 1) * 15 * SR) + int(2 * SR))
    seg = np.arange(end - start) / SR
    env = np.minimum(1.0, seg / 3.0) * np.minimum(
        1.0, np.maximum(0.0, (end - start) / SR - seg) / 3.0)
    env = np.clip(env, 0.0, 1.0)
    for f in freqs:
        for det in (-1.002, 1.0, 1.002):
            pad[start:end] += 0.05 * np.sin(2 * np.pi * f * det * seg) * env
            pad[start:end] += 0.015 * np.sin(2 * np.pi * f * 2 * det * seg) * env

# --- sparkle arpeggio: pentatonic plucks, one note every 0.5 s ---
PENTA = [440.00, 523.25, 587.33, 659.25, 783.99, 880.00, 1046.50, 1174.66]
arp = np.zeros(N)
rng = np.random.default_rng(7)
for k in range(120):
    onset = int(k * 0.5 * SR)
    length = int(1.8 * SR)
    end = min(N, onset + length)
    seg = np.arange(end - onset) / SR
    f = PENTA[(k * 5 + 2) % len(PENTA)] if k % 4 else PENTA[k % len(PENTA)]
    decay = np.exp(-seg * 2.2)
    arp[onset:end] += 0.10 * np.sin(2 * np.pi * f * seg) * decay
    arp[onset:end] += 0.04 * np.sin(2 * np.pi * f * 2 * seg) * decay

# --- soft sub drone ---
drone = 0.06 * np.sin(2 * np.pi * 55.0 * t) + 0.03 * np.sin(2 * np.pi * 82.41 * t)

mix = pad + arp + drone
# master fades
fade_in = np.minimum(1.0, t / 2.0)
fade_out = np.minimum(1.0, np.maximum(0.0, (DUR - t) / 4.0))
mix *= fade_in * fade_out
mix /= np.max(np.abs(mix)) * 1.25  # peak ~ -1.9 dBFS

stereo = np.stack([mix, mix * 0.97], axis=1)
pcm = (stereo * 32767).astype(np.int16)
with open("audio.wav", "wb") as fh:
    import wave
    w = wave.open(fh, "wb")
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
    w.close()
print("audio.wav written:", N / SR, "seconds")
