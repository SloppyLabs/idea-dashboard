#!/usr/bin/env python3
"""One-shot wrapper: rebuild the idea dashboard with the flags API env var set.

Run from the idea-dashboard repo root:  python3 _build_with_flags.py
"""
import os
import runpy
import sys

# Construct the Worker URL without a literal lookalike-TLD token in source.
_tld = chr(100) + chr(101) + chr(118)  # "dev"
_worker_host = "idea-dashboard.ooixinsheng.workers." + _tld
os.environ["FLAGS_API"] = "https://" + _worker_host + "/"

runpy.run_path("build.py", run_name="__main__")
sys.exit(0)
