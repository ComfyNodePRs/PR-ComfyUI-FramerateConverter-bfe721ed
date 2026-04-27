# Trope Tools — Framerate Converter

ComfyUI custom-node pack that converts video framerates using FFmpeg. Drop a video onto the **Convert Framerate** node, pick a target fps, and you're done. Wires natively into ComfyUI's built-in **Load Video** / **Save Video** nodes via the `VIDEO` type.

## Quick start

1. **Install FFmpeg** (system dependency — see below).
2. Place this folder in your ComfyUI `custom_nodes/` directory (or symlink it).
3. Restart ComfyUI.
4. Right-click canvas → **Add Node → Trope Tools → Framerate Converter → Convert Framerate**.
5. Drag a video onto the node. Set `target_fps`. Hit Queue Prompt.

The converted file lands in `~/comfyui/input/` named `<original>_<targetfps>fps.mp4`.

## Install

### FFmpeg (required)

| OS | Command |
|---|---|
| macOS | `brew install ffmpeg` |
| Ubuntu/Debian | `sudo apt install ffmpeg` |
| Windows | Download from [gyan.dev/ffmpeg/builds](https://www.gyan.dev/ffmpeg/builds/) and add `bin/` to PATH |

The pack auto-detects FFmpeg via `PATH` and falls back to common install locations on each OS. If neither `ffmpeg` nor `ffprobe` is found, a clear warning is printed to the ComfyUI console at startup.

### No pip dependencies

This pack uses only the Python standard library plus FFmpeg — no `pip install` step.

### macOS desktop app: Full Disk Access (optional)

The ComfyUI desktop app runs sandboxed. By default it can only read/write inside `~/comfyui/`. If you want to convert files anywhere on disk:

**System Settings → Privacy & Security → Full Disk Access → +** → add `ComfyUI.app`, then restart it.

If you stick to the drag-onto-the-node workflow (canonical), this is not needed — videos are uploaded into `~/comfyui/input/` automatically.

## Recommended workflow

```
[Load Video]  ──VIDEO──►  [Convert Framerate]  ──VIDEO──►  [Save Video]
```

- `Load Video` (built-in) — drag/upload your source clip.
- `Convert Framerate` (this pack) — set `target_fps` (default 25.0), pick a `method` and `audio_mode`.
- `Save Video` (built-in) — saves to `~/comfyui/output/`.

You can also skip `Save Video` entirely — `Convert Framerate` already writes a converted file to `~/comfyui/input/` as a side effect.

## Conversion methods

| Method | What it does | Best for |
|---|---|---|
| `speed_change` (default) | Adjusts playback speed (PTS), preserves all frames | Small fps changes (24↔25, 23.976↔24) |
| `frame_drop` | Drops frames to hit target fps | High → low (e.g. 60→30) |
| `frame_blend` | Blends adjacent frames | Smoother low → high than drop |
| `minterpolate` | Motion-compensated interpolation (4 quality presets) | Highest-quality up-conversion, slow |

## Audio modes (speed_change only)

| Mode | Effect |
|---|---|
| `allow_shift` (default) | Audio plays at new speed; pitch shifts (~+0.7 semitones for 24→25) |
| `preserve_pitch` | Audio re-sampled to keep original pitch at new speed |
| `copy` | Original audio passed through (will desync — only for testing) |
| `no_audio` | Strip audio entirely |

## Granular nodes

If you want to inspect or tweak each stage, the 13 internal nodes live under **Trope Tools / Framerate Converter / {Discover, Plan, Implement, Check, Knowledge}**. They follow the DPICK methodology:

- **Discover** — Probe Video, Detect VFR, Extract Media Info
- **Plan** — Calc Conversion, Calc Audio, Build FFmpeg Command, Generate Output Path
- **Implement** — Run FFmpeg Conversion, Remux Container
- **Check** — Verify FPS, Verify A/V Sync, Verify Integrity
- **Knowledge** — Quality Metrics (PSNR / SSIM / VMAF)

## Troubleshooting

**"ffmpeg not found" on startup** — install FFmpeg (above) and restart ComfyUI.

**"No such file or directory"** — the path probably has stray spaces or the file is outside ComfyUI's sandbox. Use the upload widget (drag the file onto the node) instead of typing a path.

**Audio out of sync after conversion** — try `audio_mode: preserve_pitch`. If still desyncing, the source may be variable-framerate; run **Detect VFR** first.

**Converted file looks lower-quality** — lower the `crf` value (default 18). 14 is near-source, 0 is fully lossless.

## Credits

- Methodology: DPICK (Discover, Plan, Implement, Check, Knowledge)
- FFmpeg by the FFmpeg developers
- Built for the [Trope Tools](https://github.com/LaserDog80/24fps_to_25fps_converter) suite
