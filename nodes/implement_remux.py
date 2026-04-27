"""
DPICK_Implement_Remux — Remux a video into a different container format.

Stream-copies all tracks (no re-encoding) into the target container.
"""

import os
import subprocess

from ._ffmpeg import FFMPEG


FORMATS = ["mov", "mp4", "mkv"]
FORMAT_EXT = {
    "mov": ".mov",
    "mp4": ".mp4",
    "mkv": ".mkv",
}


class DPICK_Implement_Remux:
    """Remux a video file into a different container format."""

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "input_path": ("STRING", {"default": "", "multiline": False}),
                "target_format": (FORMATS, {"default": "mov"}),
            },
            "optional": {
                "output_dir": ("STRING", {"default": "", "multiline": False}),
            },
        }

    RETURN_TYPES = ("STRING", "BOOLEAN",)
    RETURN_NAMES = ("output_path", "success",)
    FUNCTION = "execute"
    CATEGORY = "Trope Tools/Framerate Converter/Implement"
    OUTPUT_NODE = True

    def execute(self, input_path, target_format, output_dir=""):
        target_ext = FORMAT_EXT[target_format]
        basename = os.path.basename(input_path)
        stem, current_ext = os.path.splitext(basename)

        # Skip if already in target format
        if current_ext.lower() == target_ext.lower():
            return (input_path, True,)

        new_name = f"{stem}_remux{target_ext}"
        if output_dir:
            output_path = os.path.join(output_dir, new_name)
        else:
            output_path = os.path.join(os.path.dirname(input_path), new_name)

        # Collision avoidance
        if os.path.exists(output_path):
            base, ext = os.path.splitext(output_path)
            counter = 1
            while os.path.exists(output_path):
                output_path = f"{base}_{counter}{ext}"
                counter += 1

        cmd = [
            FFMPEG, "-y",
            "-i", input_path,
            "-c", "copy",
            output_path,
        ]

        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
            if result.returncode != 0:
                return (output_path, False,)
            return (output_path, True,)
        except subprocess.TimeoutExpired:
            return (output_path, False,)
        except FileNotFoundError:
            return (output_path, False,)

    @classmethod
    def IS_CHANGED(cls, input_path, target_format, output_dir=""):
        return float("NaN")


if __name__ == "__main__":
    node = DPICK_Implement_Remux()
    print("Remux node loaded. Requires a real video file to test.")
    print(f"Supported formats: {FORMATS}")
