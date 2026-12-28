
# Ensure Windows console output supports international filenames.
try:
    import sys
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass
from .generate_parallax import main

if __name__ == "__main__":
    main()
