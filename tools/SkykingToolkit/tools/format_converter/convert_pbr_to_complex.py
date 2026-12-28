
# Ensure Windows console output supports international filenames.
try:
    import sys
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass
import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
TOOLKIT_DIR = APP_DIR.parents[1]
sys.path.insert(0, str(TOOLKIT_DIR))

from engine.tool_cli import pbr_to_complex_main


def main(config_path=None):
    return pbr_to_complex_main(config_path=config_path)


if __name__ == "__main__":
    main()
