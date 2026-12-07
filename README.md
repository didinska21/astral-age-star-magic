# Astral Age Sprint: One Minute of Star Magic

A 45-second vertical pilot for an 80s New Age space magic fantasy series, made entirely from original generated images and an original synthesized synth-pad score. No borrowed material is used.

[![make.fun competition](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![make.fun rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/didinska21/astral-age-star-magic/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![make.fun reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/didinska21/astral-age-star-magic/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

## The pilot

Eight shots trace a hooded traveller's passage through a universe of chrome, crystal, and living starlight. The 45-second journey opens on a cliff beneath a vast nebula and returns to the traveller at dawn, giving this glimpse of an 80s New Age space fantasy a visual refrain.

## The eight shots

Each shot lasts 6.15 seconds, with a 0.60-second crossfade into the next. Shot `n` begins at `(n - 1) × 5.55` seconds and ends 6.15 seconds later; the overlapping windows below cover the full 45-second video.

| Shot | Time window (seconds) | What happens |
| --- | --- | --- |
| 1 | 0.00–6.15 | On a chrome cliff beneath a huge nebula, golden sigils ignite around the traveller. |
| 2 | 5.55–11.70 | Glowing runes float through a crystal cavern, lighting its faceted depths. |
| 3 | 11.10–17.25 | The traveller crosses a bridge of light through a temple of chrome geometry. |
| 4 | 16.65–22.80 | A comet cuts through a gathering nebula storm. |
| 5 | 22.20–28.35 | The traveller raises the crystal staff as a ring of sigils bursts outward. |
| 6 | 27.75–33.90 | Floating islands hang in space, spilling waterfalls of light. |
| 7 | 33.30–39.45 | Constellations rearrange across the traveller's star map chamber. |
| 8 | 38.85–45.00 | The traveller stands silhouetted against a dawn nebula, cloak billowing in an echo of shot 1. |

## The traveller

The original lead character wears a hood that keeps their face in shadow. A glowing golden star sigil marks their midnight-blue cloak, and a crystal staff carries the same sense of quiet, celestial power. The same character design appears in every shot, linking the changing landscapes into one journey; the opening and closing silhouettes anchor that continuity.

## Sound

The original score is a 45-second stereo synth-pad drone synthesized entirely from oscillators. Layered, gently detuned pads sit over a low C root, with slow swells and shimmer overtones that give the journey a spacious, suspended feeling. The music fades in at the opening and out at the close. It uses no samples or borrowed music.

## How it was made

The eight original scene images are kept in [scenes/](scenes/). [make_video.py](make_video.py) uses NumPy to synthesize the drone, then assembles the images in FFmpeg with slow zooms and seven crossfades. The competition's own commands were used to make [keyframes.jpg](keyframes.jpg), an eight-still contact sheet. [main.py](main.py) copies that sheet to `/output/entry.png`.

## Verified

The checked deliverables and timing are:

- [video.mp4](video.mp4): exactly **45.000 seconds**, **1080×1920**, with **H.264 video + AAC audio**, at **25.89 MiB**.
- [keyframes.jpg](keyframes.jpg): **1004×886**, **396,400 bytes**, made with the competition's own commands.
- [main.py](main.py): copies `keyframes.jpg` to `/output/entry.png`.
- Every judge sampling time falls at least **2.29 seconds clear of any crossfade**, placing each sample within its intended shot.

## Files

- [video.mp4](video.mp4) — the finished 45-second vertical pilot, including the original score.
- [keyframes.jpg](keyframes.jpg) — the eight-still contact sheet generated with the competition's commands.
- [main.py](main.py) — the entry script that copies the contact sheet to `/output/entry.png`.
- [make_video.py](make_video.py) — the audio synthesis, video assembly, and timing and format verification script.
- [scenes/](scenes/) — the eight original scene images used to build the pilot.
- [LICENSE](LICENSE) — the project's MIT license.
- [.makefun/owner.json](.makefun/owner.json) — the repository's make.fun ownership metadata.

## Rebuild

Install Python 3, NumPy, FFmpeg with libx264 support, and ffprobe, then run from the repository root:

```sh
python3 make_video.py
```

The script synthesizes `drone.wav`, renders `video.mp4` from the scene images, and checks the shot timing and output format. The resulting video is exactly 45 seconds long at 1080×1920, with H.264 video and AAC audio.

License: [MIT](LICENSE).
