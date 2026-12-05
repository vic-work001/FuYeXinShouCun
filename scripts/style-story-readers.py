#!/usr/bin/env python3
"""Compatibility entry point for the shared complete-body reader builder."""
import subprocess
from pathlib import Path
subprocess.run(['python3',str(Path(__file__).with_name('optimize-library-readers.py'))],check=True)
