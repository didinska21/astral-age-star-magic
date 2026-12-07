# Astral Age Sprint: One Minute of Star Magic

A 45-second vertical pilot for an 80s New Age space magic fantasy series, made entirely from original generated images and an original synthesized synth-pad score. No borrowed material is used.

[![make.fun competition](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![make.fun rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/didinska21/astral-age-star-magic/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![make.fun reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/didinska21/astral-age-star-magic/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

## The pilot

Eight shots unfold over 45 seconds, following one original lead character: a hooded traveller wearing a star-sigil cloak. We meet the traveller in the first shot and return to them in the last.

## How it was made

The eight scene images live in [scenes/](scenes/). [make_video.py](make_video.py) synthesizes an original drone with NumPy and assembles the images with FFmpeg zooms and crossfades. [keyframes.jpg](keyframes.jpg) is the eight-still sheet made with the competition's own commands; [main.py](main.py) copies that sheet to `/output/entry.png`.

## Rebuild

With Python 3, NumPy, FFmpeg (including libx264), and ffprobe installed, run this command from the repository root:

```sh
python3 make_video.py
```

The resulting `video.mp4` is 45 seconds long, 1080×1920, with H.264 video and AAC audio.

License: [MIT](LICENSE).
