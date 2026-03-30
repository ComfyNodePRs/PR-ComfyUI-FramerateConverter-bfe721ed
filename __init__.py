"""
ComfyUI Custom Nodes — DPICK Framerate Converter

Converts the 24fps-to-25fps video framerate conversion tool into modular
ComfyUI nodes organized by the DPICK methodology:
  D - Discover: Analyze inputs, detect properties
  P - Plan: Calculate parameters, build commands
  I - Implement: Execute conversions
  C - Check: Verify outputs
  K - Knowledge: Metrics, reporting
"""

from .nodes.discover_probe_video import DPICK_Discover_ProbeVideo
from .nodes.discover_detect_vfr import DPICK_Discover_DetectVFR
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

NODE_CLASS_MAPPINGS = {
    "dpick_Discover_ProbeVideo": DPICK_Discover_ProbeVideo,
    "dpick_Discover_DetectVFR": DPICK_Discover_DetectVFR,
    "dpick_Plan_CalcConversion": DPICK_Plan_CalcConversion,
    "dpick_Plan_CalcAudio": DPICK_Plan_CalcAudio,
    "dpick_Plan_BuildCommand": DPICK_Plan_BuildCommand,
    "dpick_Plan_GenOutputPath": DPICK_Plan_GenOutputPath,
    "dpick_Implement_Convert": DPICK_Implement_Convert,
    "dpick_Implement_Remux": DPICK_Implement_Remux,
    "dpick_Check_VerifyFPS": DPICK_Check_VerifyFPS,
    "dpick_Check_VerifySync": DPICK_Check_VerifySync,
    "dpick_Check_VerifyIntegrity": DPICK_Check_VerifyIntegrity,
    "dpick_Knowledge_QualityMetrics": DPICK_Knowledge_QualityMetrics,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "dpick_Discover_ProbeVideo": "Probe Video (DPICK)",
    "dpick_Discover_DetectVFR": "Detect VFR (DPICK)",
    "dpick_Plan_CalcConversion": "Calc Conversion (DPICK)",
    "dpick_Plan_CalcAudio": "Calc Audio (DPICK)",
    "dpick_Plan_BuildCommand": "Build FFmpeg Command (DPICK)",
    "dpick_Plan_GenOutputPath": "Generate Output Path (DPICK)",
    "dpick_Implement_Convert": "Convert Video (DPICK)",
    "dpick_Implement_Remux": "Remux Video (DPICK)",
    "dpick_Check_VerifyFPS": "Verify FPS (DPICK)",
    "dpick_Check_VerifySync": "Verify A/V Sync (DPICK)",
    "dpick_Check_VerifyIntegrity": "Verify Integrity (DPICK)",
    "dpick_Knowledge_QualityMetrics": "Quality Metrics (DPICK)",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
