"""
DPICK_Check_VerifyIntegrity — Verify output video is not corrupted.

Performs a full decode test by running ffmpeg -f null, checking for
decode errors in stderr output.
"""

import subprocess


class DPICK_Check_VerifyIntegrity:
    """Verify output video file integrity via full decode test."""

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "video_path": ("STRING", {"default": "", "multiline": False}),
            },
        }

    RETURN_TYPES = ("BOOLEAN", "STRING",)
    RETURN_NAMES = ("passed", "message",)
    FUNCTION = "execute"
    CATEGORY = "DPICK/Check"

    def execute(self, video_path):
        cmd = [
            "ffmpeg",
            "-v", "error",
            "-i", video_path,
            "-f", "null",
            "-",
        ]

        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=300,
            )
        except subprocess.TimeoutExpired:
            return (False, "FAIL: Decode verification timed out (5 min limit)",)
        except FileNotFoundError:
            return (False, "FAIL: ffmpeg not found",)

        if result.returncode != 0:
            return (False, f"FAIL: File failed to decode — {result.stderr.strip()}",)

        stderr = result.stderr.strip()
        if stderr:
            return (False, f"FAIL: Decode warnings — {stderr}",)

        return (True, "PASS: Full decode completed with zero errors",)

    @classmethod
    def IS_CHANGED(cls, video_path):
        # Re-run if the file might have changed
        import os
        try:
            stat = os.stat(video_path)
            return f"{stat.st_mtime}_{stat.st_size}"
        except OSError:
            return float("NaN")


if __name__ == "__main__":
    import sys
    node = DPICK_Check_VerifyIntegrity()
    if len(sys.argv) > 1:
        passed, msg = node.execute(sys.argv[1])
        print(msg)
    else:
        print("Usage: python check_verify_integrity.py <video_path>")
