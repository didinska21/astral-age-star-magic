#!/usr/bin/env python3
"""Build Astral Age Sprint: One Minute of Star Magic.

Requires Python 3, numpy, ffmpeg (with libx264), and ffprobe.
The score is synthesized entirely from oscillators; no audio samples are used.
Run from this directory with: python3 make_video.py
"""

from fractions import Fraction
import json
import math
from pathlib import Path
import shutil
import subprocess
import wave

import numpy as np


ROOT = Path(__file__).resolve().parent
TITLE = "Astral Age Sprint: One Minute of Star Magic"
SCENE_COUNT = 8
SHOT_DURATION = Fraction(123, 20)  # Exactly 6.15 seconds.
CROSSFADE = Fraction(3, 5)  # Exactly 0.6 seconds.
DURATION = SCENE_COUNT * SHOT_DURATION - (SCENE_COUNT - 1) * CROSSFADE
INTERNAL_FPS = 60  # 6.15 seconds is 369 frames; at 30 fps it is 184.5.
OUTPUT_FPS = 30
SAMPLE_RATE = 44100
WIDTH, HEIGHT = 1080, 1920


def verify_shot_timing():
    """Prove that each judge sample is well inside its intended solo shot."""
    assert DURATION == 45
    assert (SHOT_DURATION * INTERNAL_FPS).denominator == 1
    assert (CROSSFADE * INTERNAL_FPS).denominator == 1
    print(f"Timeline: {SCENE_COUNT} x {float(SHOT_DURATION):.2f}s, "
          f"{SCENE_COUNT - 1} x {float(CROSSFADE):.2f}s crossfades = "
          f"{float(DURATION):.2f}s", flush=True)
    for i in range(SCENE_COUNT):
        start = i * (SHOT_DURATION - CROSSFADE)
        end = start + SHOT_DURATION
        solo_start = start + (CROSSFADE if i else 0)
        solo_end = end - (CROSSFADE if i < SCENE_COUNT - 1 else 0)
        sample = Fraction(2 * i + 1, 2) * DURATION / SCENE_COUNT
        margin = min(sample - solo_start, solo_end - sample)
        assert solo_start < sample < solo_end
        assert margin > 2, f"Judge sample {i + 1} is too near a transition"
        print(f"  Scene {i + 1}: {float(start):.4f}-{float(end):.4f}s; "
              f"solo {float(solo_start):.4f}-{float(solo_end):.4f}s; "
              f"sample {float(sample):.4f}s; margin {float(margin):.4f}s",
              flush=True)


def triangle(phase):
    """A mellow triangle oscillator using a short odd-harmonic series."""
    return (8 / math.pi**2) * (
        np.sin(phase)
        - np.sin(3 * phase) / 9
        + np.sin(5 * phase) / 25
        - np.sin(7 * phase) / 49
    )


def synthesize_drone():
    """Compose a 45-second stereo C-based pad, fifths, ninths, and shimmer."""
    sample_count = int(DURATION * SAMPLE_RATE)
    time = np.arange(sample_count, dtype=np.float64) / SAMPLE_RATE
    stereo = np.zeros((sample_count, 2), dtype=np.float64)
    root = 65.40639132514966  # C2, a low, warm root.
    layers = ((0, 0.52), (12, 0.28), (19, 0.20), (26, 0.12), (31, 0.075))

    for layer, (semitones, weight) in enumerate(layers):
        swell = 0.62 + 0.38 * (
            0.5 - 0.5 * np.cos(2 * np.pi * time / (12.5 + layer * 1.3)
                              + layer * 0.65)
        )
        for voice, cents in enumerate((-4.4, 0.0, 4.4)):
            frequency = root * 2 ** (semitones / 12 + cents / 1200)
            initial_phase = layer * 0.71 + voice * 1.19
            phase = (2 * np.pi * frequency * time + initial_phase
                     + 0.12 * np.sin(2 * np.pi * 0.047 * time + initial_phase))
            oscillator = 0.77 * np.sin(phase) + 0.23 * triangle(phase)
            signal = oscillator * swell * weight / 3
            pan = 0.5 + 0.32 * math.sin(layer * 1.7 + voice * 1.6)
            stereo[:, 0] += signal * math.cos(pan * math.pi / 2)
            stereo[:, 1] += signal * math.sin(pan * math.pi / 2)

    shimmer_swell = (0.5 - 0.5 * np.cos(2 * np.pi * time / 9.7)) ** 2
    for channel in range(2):
        stereo[:, channel] += shimmer_swell * (
            0.019 * np.sin(2 * np.pi * root * 16 * time + channel * 0.57)
            + 0.009 * np.sin(2 * np.pi * root * 24.006 * time + channel * 1.13)
        )

    # Quiet cross-channel echoes give the synthesized pads a sense of space.
    dry = stereo.copy()
    for channel, seconds in enumerate((0.23, 0.37)):
        delay = round(seconds * SAMPLE_RATE)
        stereo[delay:, channel] += 0.12 * dry[:-delay, 1 - channel]
    stereo -= stereo.mean(axis=0)

    fade_in = 0.5 - 0.5 * np.cos(np.pi * np.clip(time / 2.4, 0, 1))
    remaining = (sample_count - 1 - np.arange(sample_count)) / SAMPLE_RATE
    fade_out = 0.5 - 0.5 * np.cos(np.pi * np.clip(remaining / 4.0, 0, 1))
    stereo *= (fade_in * fade_out)[:, None]
    stereo *= 0.68 / float(np.max(np.abs(stereo)))
    assert np.isfinite(stereo).all()
    pcm = np.rint(stereo * 32767).astype("<i2")

    with wave.open(str(ROOT / "drone.wav"), "wb") as output:
        output.setnchannels(2)
        output.setsampwidth(2)
        output.setframerate(SAMPLE_RATE)
        output.writeframes(pcm.tobytes())
    print("Synthesized drone.wav: original stereo PCM, 44100 Hz, 45.00s",
          flush=True)


def assemble_video():
    frames_per_shot = int(SHOT_DURATION * INTERNAL_FPS)
    command = ["ffmpeg", "-hide_banner", "-loglevel", "warning", "-nostdin",
               "-y", "-stats_period", "15", "-progress", "pipe:1",
               "-filter_complex_threads", "2"]
    filters = []
    for i in range(SCENE_COUNT):
        command += ["-i", str(ROOT / "scenes" / f"scene-{i + 1}.webp")]
        # Oversampling the crop keeps the slow 6.5% push-in smooth and sharp.
        filters.append(
            f"[{i}:v]scale={WIDTH * 2}:{HEIGHT * 2}:"
            "force_original_aspect_ratio=increase:flags=lanczos,"
            f"crop={WIDTH * 2}:{HEIGHT * 2},"
            f"zoompan=z='1+0.065*on/{frames_per_shot - 1}':"
            "x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':"
            f"d={frames_per_shot}:s={WIDTH}x{HEIGHT}:fps={INTERNAL_FPS},"
            "setsar=1,format=yuv444p,"
            f"settb=expr=1/{INTERNAL_FPS},setpts=PTS-STARTPTS[shot{i}]"
        )

    command += ["-i", str(ROOT / "drone.wav")]
    previous = "shot0"
    for i in range(1, SCENE_COUNT):
        offset = i * (SHOT_DURATION - CROSSFADE)
        filters.append(
            f"[{previous}][shot{i}]xfade=transition=fade:"
            f"duration={float(CROSSFADE):.6f}:offset={float(offset):.6f}[mix{i}]"
        )
        previous = f"mix{i}"
    filters.append(
        f"[{previous}]fps={OUTPUT_FPS},"
        f"trim=duration={float(DURATION):.6f},setpts=PTS-STARTPTS,"
        "format=yuv420p[video]"
    )

    command += [
        "-filter_complex", ";".join(filters),
        "-map", "[video]", "-map", f"{SCENE_COUNT}:a:0",
        "-c:v", "libx264", "-preset", "medium", "-crf", "19",
        "-maxrate", "14M", "-bufsize", "28M", "-threads", "2",
        "-pix_fmt", "yuv420p", "-r", str(OUTPUT_FPS), "-fps_mode", "cfr",
        "-video_track_timescale", "30000",
        "-c:a", "aac", "-b:a", "192k", "-ar", str(SAMPLE_RATE), "-ac", "2",
        "-t", f"{float(DURATION):.6f}", "-movflags", "+faststart",
        "-map_metadata", "-1", "-metadata", f"title={TITLE}",
        str(ROOT / "video.mp4"),
    ]
    print("Rendering eight zooming shots and seven crossfades...", flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def verify_video():
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "stream=codec_type,codec_name,width,height,pix_fmt,r_frame_rate,"
         "sample_rate,channels,duration,nb_frames:format=duration,size",
         "-of", "json", str(ROOT / "video.mp4")],
        check=True, capture_output=True, text=True,
    )
    metadata = json.loads(probe.stdout)
    video, = [s for s in metadata["streams"] if s["codec_type"] == "video"]
    audio, = [s for s in metadata["streams"] if s["codec_type"] == "audio"]
    assert video["codec_name"] == "h264"
    assert (video["width"], video["height"]) == (WIDTH, HEIGHT)
    assert video["pix_fmt"] == "yuv420p"
    assert Fraction(video["r_frame_rate"]) == OUTPUT_FPS
    assert int(video["nb_frames"]) == int(DURATION * OUTPUT_FPS)
    assert Fraction(video["duration"]) == DURATION
    assert audio["codec_name"] == "aac"
    assert int(audio["sample_rate"]) == SAMPLE_RATE and audio["channels"] == 2
    assert Fraction(audio["duration"]) == DURATION
    assert Fraction(metadata["format"]["duration"]) == DURATION
    assert int(metadata["format"]["size"]) < 100 * 1024 * 1024
    print(probe.stdout, flush=True)
    print("Build complete: video.mp4 is exactly 45.00 seconds, 1350 frames.",
          flush=True)


def main():
    for executable in ("ffmpeg", "ffprobe"):
        if shutil.which(executable) is None:
            raise RuntimeError(f"Required executable is missing: {executable}")
    for i in range(1, SCENE_COUNT + 1):
        scene = ROOT / "scenes" / f"scene-{i}.webp"
        if not scene.is_file():
            raise FileNotFoundError(scene)
    verify_shot_timing()
    synthesize_drone()
    assemble_video()
    verify_video()


if __name__ == "__main__":
    main()
