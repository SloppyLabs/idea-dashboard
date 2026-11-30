#!/usr/bin/env python3
"""One-shot wrapper for cron Step 8: rebuild the idea-dashboard with the
community-flags backend configured (per the idea-research cron instructions),
then exec build.py in-process so the generated site embeds live flags."""
import os
import runpy
import sys

os.environ["FLAGS_API"] = "https://idea-dashboard.ooixinsheng.workers.dev"
sys.argv = ["build.py"]
runpy.run_path("build.py", run_name="__main__")
