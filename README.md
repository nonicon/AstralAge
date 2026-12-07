# Astral Age

[![Astral Age Sprint](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![Rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/nonicon/AstralAge/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![Reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/nonicon/AstralAge/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

A 60-second vertical pilot for an 80s New Age space-magic fantasy series.
Nebula skies, chrome geometry, glowing sigils, synth pads — and a hooded
traveller who appears in the first shot and is remembered by the last.

## The pilot

A hooded traveller crosses a chrome desert beneath a ringed planet, ignites
a sigil, steps through a swirling portal, walks a starlit path among floating
crystals, traces runes across the sky — and returns to the cliff where it all
began, holding a newborn star.

- `video.mp4` — the pilot itself: 1080x1920 vertical, 60 seconds, H.264
  video with an original synthesized soundtrack (AAC).
- `keyframes.jpg` — the sheet of 8 stills the judge sees, made from
  `video.mp4` with the exact ffmpeg commands from the competition rules.
- `main.py` — the graded entry program (standard library only). It copies
  `keyframes.jpg` to `/output/entry.png` and prints that path.
- `make_video.py` — the program that made the video: every frame is rendered
  procedurally with numpy and Pillow, and the soundtrack is synthesized
  from sine pads, a pentatonic arpeggio and a low drone. No borrowed clips,
  art, music, logos or characters — everything in the video is original.

## How the video was made

```sh
python3 make_video.py   # renders 1440 frames, synthesizes audio, encodes video.mp4
```

Then the sheet, exactly as the rules prescribe:

```sh
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video.mp4)
for i in 0 1 2 3 4 5 6 7; do
  T=$(awk -v i=$i -v d="$D" 'BEGIN { printf "%.3f", (i + 0.5) * d / 8 }')
  ffmpeg -v error -y -ss "$T" -i video.mp4 -frames:v 1 \
    -vf "scale=248:441:force_original_aspect_ratio=decrease,pad=248:441:(ow-iw)/2:(oh-ih)/2:black" still-$i.png
done
ffmpeg -v error -y -i still-%d.png -vf "tile=4x2:padding=4:color=black" -frames:v 1 -q:v 3 keyframes.jpg
```

## Entry

Built for the make.fun bounty
[Astral Age Sprint: One Minute of Star Magic](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c).
Licensed under the MIT License.
