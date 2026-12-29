"""Check the Tailwind catalog and its offline-generated Blood modules."""

import argparse
from pathlib import Path

from tailwind_catalog import MODIFIERS, SLOTS, THEME, UTILITIES, check_catalog
from tailwind_codegen import files


ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check-catalog", action="store_true", help="check the source catalog")
    mode.add_argument("--write", action="store_true", help="regenerate Blood files offline")
    args = parser.parse_args()
    check_catalog()
    if not args.check_catalog:
        for name, body in files().items():
            data = body.encode()
            target = ROOT / name
            if args.write:
                target.write_bytes(data)
            elif not target.is_file() or target.read_bytes() != data:
                parser.exit(1, f"Stale {name}. Run python3 -B tools/tailwind.py --write\n")
    print(f"Tailwind catalog: {len(UTILITIES)} utilities, {len(SLOTS)} conflict slots, "
          f"{len(MODIFIERS)} modifiers and {len(THEME)} default theme tokens")


if __name__ == "__main__":
    main()
