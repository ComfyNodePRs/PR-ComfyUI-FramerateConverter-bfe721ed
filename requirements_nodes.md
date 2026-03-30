# Community / External Node Dependencies

This document lists all community and external ComfyUI node packs needed
to complete the full framerate conversion workflow alongside the DPICK nodes.

## Required System Dependencies

| Dependency | Purpose | Install |
|-----------|---------|---------|
| **FFmpeg** | Video conversion, probing, quality metrics | `apt install ffmpeg` / `brew install ffmpeg` |
| **ffprobe** | Media analysis (bundled with FFmpeg) | Included with FFmpeg |

## Optional Community Node Packs

These are not required for the DPICK nodes to function, but provide
alternative/complementary capabilities for building richer workflows.

| Pack | Repository | Nodes Used | Purpose |
|------|-----------|------------|---------|
| ComfyUI-VideoHelperSuite | [Kosinkadink/ComfyUI-VideoHelperSuite](https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite) | `VHS_VideoInfo`, `VHS_VideoCombine`, `Load Video (FFmpeg)` | Alternative video loading/saving, metadata extraction |
| ComfyUI-Frame-Interpolation | [Fannovel16/ComfyUI-Frame-Interpolation](https://github.com/Fannovel16/ComfyUI-Frame-Interpolation) | `RIFE VFI` | AI-based frame interpolation (alternative to FFmpeg minterpolate) |

## DPICK Nodes (This Pack) — No External Python Dependencies

All 12 DPICK nodes use only the Python standard library and shell out to
FFmpeg/ffprobe. No pip packages are required beyond what ComfyUI itself provides.

| Node | Category | Dependencies |
|------|----------|-------------|
| DPICK_Discover_ProbeVideo | Discover | ffprobe |
| DPICK_Discover_DetectVFR | Discover | ffprobe |
| DPICK_Plan_CalcConversion | Plan | None (pure math) |
| DPICK_Plan_CalcAudio | Plan | None (pure math) |
| DPICK_Plan_BuildCommand | Plan | None (string building) |
| DPICK_Plan_GenOutputPath | Plan | None (path manipulation) |
| DPICK_Implement_Convert | Implement | ffmpeg |
| DPICK_Implement_Remux | Implement | ffmpeg |
| DPICK_Check_VerifyFPS | Check | ffprobe |
| DPICK_Check_VerifySync | Check | ffprobe |
| DPICK_Check_VerifyIntegrity | Check | ffmpeg |
| DPICK_Knowledge_QualityMetrics | Knowledge | ffmpeg (PSNR/SSIM), libvmaf (optional) |
