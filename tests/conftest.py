from pathlib import Path
import sys


CASE_ROOT = Path(__file__).resolve().parents[1]

if str(CASE_ROOT) not in sys.path:
    sys.path.insert(0, str(CASE_ROOT))
