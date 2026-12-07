#!/usr/bin/env python3
"""Astral Age Sprint — video assembler.

Builds video.mp4 (1080x1920, H.264 + AAC, 60 s) from the eight original
scene stills in scenes/ (generated for this entry) and the original
synth-pad soundtrack in audio.wav.

Each still gets a slow Ken Burns zoom/pan (8.4 s), scenes crossfade
1 s into the next, and the result is trimmed to exactly 60 s.
Run:  python3 make_video.py   (needs ffmpeg/ffprobe on PATH)
"""
import subprocess
import sys
import os

SCENES = [f"scenes/scene{i}.webp" for i in range(1, 9)]
FPS = 30
SCENE_LEN = 8.4          # seconds per scene clip
FADE = 1.0               # crossfade seconds
W, H = 1080, 1920

# Alternate zoom direction per scene so the motion varies.
ZOOMS = [
    "zoompan=z='min(zoom+0.00045,1.10)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'",
    "zoompan=z='if(eq(on,0),1.10,max(zoom-0.00045,1.0))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'",
    "zoompan=z='min(zoom+0.00045,1.10)':x='(iw-iw/zoom)*on/250':y='ih/2-(ih/zoom/2)'",
    "zoompan=z='if(eq(on,0),1.10,max(zoom-0.00045,1.0))':x='(iw-iw/zoom)*(1-on/250)':y='ih/2-(ih/zoom/2)'",
    "zoompan=z='min(zoom+0.00045,1.10)':x='iw/2-(iw/zoom/2)':y='(ih-ih/zoom)*on/250'",
    "zoompan=z='if(eq(on,0),1.10,max(zoom-0.00045,1.0))':x='iw/2-(iw/zoom/2)':y='(ih-ih/zoom)*(1-on/250)'",
    "zoompan=z='min(zoom+0.00045,1.10)':x='(iw-iw/zoom)*on/250':y='(ih-ih/zoom)*on/250'",
    "zoompan=z='if(eq(on,0),1.10,max(zoom-0.00045,1.0))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'",
]

frames = int(SCENE_LEN * FPS)
inputs = []
filters = []
for i, scene in enumerate(SCENES):
    if not os.path.exists(scene):
        sys.exit(f"missing scene still: {scene}")
    inputs += ["-loop", "1", "-t", str(SCENE_LEN), "-i", scene]
    filters.append(
        f"[{i}:v]scale=1152:2048,{ZOOMS[i]}:d={frames}:s={W}x{H}:fps={FPS},"
        f"format=yuv420p[v{i}]"
    )

# Chain 1 s crossfades: offset k = (k+1)*SCENE_LEN - (k+1)*FADE
chain = "[v0]"
for k in range(1, 8):
    offset = k * (SCENE_LEN - FADE)  # 7.4, 14.8, 22.2, ...
    filters.append(f"{chain}[v{k}]xfade=transition=fade:duration={FADE}:offset={offset:.3f}[x{k}]")
    chain = f"[x{k}]"
filters.append(f"{chain}format=yuv420p[vout]")

cmd = [
    "ffmpeg", "-y", *inputs, "-i", "audio.wav",
    "-filter_complex", ";".join(filters),
    "-map", "[vout]", "-map", "8:a",
    "-c:v", "libx264", "-preset", "medium", "-crf", "20",
    "-c:a", "aac", "-b:a", "160k", "-t", "60", "-shortest",
    "-movflags", "+faststart", "video.mp4",
]
print(" ".join(cmd))
r = subprocess.run(cmd, capture_output=True, text=True)
if r.returncode != 0:
    print(r.stderr[-3000:])
    sys.exit(r.returncode)
print("video.mp4 written")
