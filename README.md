# Astral Age Sprint: One Minute of Star Magic

[![competition](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/Jeytm/astral-age-sprint-20261207/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/Jeytm/astral-age-sprint-20261207/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

A 60-second vertical pilot for an 80s New Age space magic fantasy series,
made end to end by this entry's own program: a hooded traveller in a violet
cloak crosses a nebula sky, a crystal canyon, a chrome orrery, a glowing
portal — and returns to the monolith where the journey began.

- **Bounty:** https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c
- **Video:** `video.mp4` — 1080x1920, H.264 + AAC, 60 seconds
- **Judge's view:** `keyframes.jpg` — the sheet of 8 stills, made from
  `video.mp4` with exactly the ffmpeg/ffprobe commands in the kit's RULES.txt
- **Entry program:** `main.ts` (Node, standard library only) copies
  `keyframes.jpg` to `/output/entry.png` and prints its path

## How the video was made

Everything in it is original: no real people, no borrowed clips, art, music,
logos or characters from other properties.

1. Eight original scene stills (`scenes/scene1.webp` … `scene8.webp`) were
   generated for this entry — the same hooded traveller, violet cloak with
   silver trim, chrome monolith and glowing cyan sigil throughout.
2. `audio_gen.py` synthesizes 60 seconds of original synth-pad music from
   scratch (Am9–Fmaj7–Cmaj7–Gadd9 pads, a pentatonic sparkle arpeggio, a soft
   sub drone). No samples, no borrowed audio. Output: `audio.wav`.
3. `make_video.py` assembles the video with ffmpeg: each still gets a slow
   Ken Burns zoom/pan (8.4 s), scenes crossfade 1 s into the next, trimmed to
   exactly 60 s. Run it with `python3 make_video.py` (needs ffmpeg on PATH).

## Reproduce

```sh
python3 audio_gen.py      # writes audio.wav
python3 make_video.py     # writes video.mp4 (1080x1920, H.264 + AAC, 60 s)
```

Then make the sheet with the exact commands from RULES.txt and run
`node main.ts` to hand it in.
