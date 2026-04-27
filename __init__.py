"""
Trope Tools — Framerate Converter

ComfyUI custom-node pack that converts video framerates using FFmpeg.
The internal node organization follows the DPICK methodology
(Discover, Plan, Implement, Check, Knowledge); this is purely an
implementation detail and is not user-facing.

Top-level node: Convert Framerate (drag a video onto it, pick a target fps).
The 13 granular nodes underneath let you customise each pipeline stage.
"""

import sys

from .nodes._ffmpeg import FFMPEG, FFPROBE, is_available
from .nodes.discover_probe_video import DPICK_Discover_ProbeVideo
from .nodes.discover_detect_vfr import DPICK_Discover_DetectVFR
from .nodes.discover_extract_media_info import DPICK_Discover_ExtractMediaInfo
from .nodes.plan_calc_conversion import DPICK_Plan_CalcConversion
from .nodes.plan_calc_audio import DPICK_Plan_CalcAudio
from .nodes.plan_build_command import DPICK_Plan_BuildCommand
from .nodes.plan_gen_output_path import DPICK_Plan_GenOutputPath
from .nodes.implement_convert import DPICK_Implement_Convert
from .nodes.implement_remux import DPICK_Implement_Remux
from .nodes.check_verify_fps import DPICK_Check_VerifyFPS
from .nodes.check_verify_sync import DPICK_Check_VerifySync
from .nodes.check_verify_integrity import DPICK_Check_VerifyIntegrity
from .nodes.knowledge_quality_metrics import DPICK_Knowledge_QualityMetrics
from .nodes.convert_framerate import DPICK_ConvertFramerate


# Surface a clear console warning if the system ffmpeg/ffprobe binaries are
# missing — otherwise users get a cryptic error on first conversion attempt.
_ffmpeg_ok, _ffprobe_ok = is_available()
if not (_ffmpeg_ok and _ffprobe_ok):
    missing = []
    if not _ffmpeg_ok:
        missing.append("ffmpeg")
    if not _ffprobe_ok:
        missing.append("ffprobe")
    print(
        f"\n[Trope Tools — Framerate Converter] WARNING: {', '.join(missing)} "
        f"not found on PATH or in common install locations.\n"
        f"  macOS:  brew install ffmpeg\n"
        f"  Linux:  apt install ffmpeg  (or distro equivalent)\n"
        f"  Windows: download from https://www.gyan.dev/ffmpeg/builds/ and "
        f"add bin/ to PATH\n"
        f"Conversion nodes will fail until this is resolved.\n",
        file=sys.stderr,
    )


NODE_CLASS_MAPPINGS = {
    # Top-level one-shot
    "trope_ConvertFramerate": DPICK_ConvertFramerate,
    # Discover
    "trope_ProbeVideo": DPICK_Discover_ProbeVideo,
    "trope_DetectVFR": DPICK_Discover_DetectVFR,
    "trope_ExtractMediaInfo": DPICK_Discover_ExtractMediaInfo,
    # Plan
    "trope_CalcConversion": DPICK_Plan_CalcConversion,
    "trope_CalcAudio": DPICK_Plan_CalcAudio,
    "trope_BuildCommand": DPICK_Plan_BuildCommand,
    "trope_GenOutputPath": DPICK_Plan_GenOutputPath,
    # Implement
    "trope_Convert": DPICK_Implement_Convert,
    "trope_Remux": DPICK_Implement_Remux,
    # Check
    "trope_VerifyFPS": DPICK_Check_VerifyFPS,
    "trope_VerifySync": DPICK_Check_VerifySync,
    "trope_VerifyIntegrity": DPICK_Check_VerifyIntegrity,
    # Knowledge
    "trope_QualityMetrics": DPICK_Knowledge_QualityMetrics,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "trope_ConvertFramerate": "Convert Framerate",
    "trope_ProbeVideo": "Probe Video",
    "trope_DetectVFR": "Detect VFR",
    "trope_ExtractMediaInfo": "Extract Media Info",
    "trope_CalcConversion": "Calc Conversion",
    "trope_CalcAudio": "Calc Audio",
    "trope_BuildCommand": "Build FFmpeg Command",
    "trope_GenOutputPath": "Generate Output Path",
    "trope_Convert": "Run FFmpeg Conversion",
    "trope_Remux": "Remux Container",
    "trope_VerifyFPS": "Verify FPS",
    "trope_VerifySync": "Verify A/V Sync",
    "trope_VerifyIntegrity": "Verify Integrity",
    "trope_QualityMetrics": "Quality Metrics",
}


__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
