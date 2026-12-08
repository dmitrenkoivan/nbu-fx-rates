"""Entry point for `python -m nbu_fx_rates`."""

import sys

from .cli import main

if __name__ == "__main__":
    sys.exit(main())
