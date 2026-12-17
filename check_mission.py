"""Convenience entry point. The canonical Playwright test is tests/check_mission.py."""
from pathlib import Path
import runpy
runpy.run_path(str(Path(__file__).resolve().parent / 'tests' / 'check_mission.py'), run_name='__main__')