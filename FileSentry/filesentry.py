"""FileSentry: inspect files without modifying them."""

import argparse
import math
from pathlib import Path


def scan_directory(folder: Path, min_size_mb: float) -> int:
    """Report empty and large files. Return the number of scan errors."""
    if not folder.exists() or not folder.is_dir():
        print(f"Error: '{folder}' is not a valid directory.")
        return 1

    min_size_bytes = min_size_mb * 1024 * 1024
    empty_files = []
    large_files = []
    errors = 0

    print(f"\nScanning: {folder.resolve()}\n")

    try:
        for path in folder.rglob("*"):
            try:
                if path.is_symlink() or not path.is_file():
                    continue

                size = path.stat().st_size

                if size == 0:
                    empty_files.append(path)
                if size >= min_size_bytes:
                    large_files.append((path, size))

            except OSError as exc:
                print(f"Warning: cannot inspect {path}: {exc}")
                errors += 1

    except OSError as exc:
        print(f"Error while scanning directory: {exc}")
        return errors + 1

    print("EMPTY FILES")
    if empty_files:
        for path in empty_files:
            print(f"  - {path}")
    else:
        print("  None found")

    print(f"\nFILES AT LEAST {min_size_mb:g} MB")
    if large_files:
        for path, size in sorted(large_files, key=lambda item: item[1], reverse=True):
            size_mb = size / (1024 * 1024)
            print(f"  - {path} ({size_mb:.2f} MB)")
    else:
        print("  None found")

    print(
        f"\nSummary: {len(empty_files)} empty file(s), "
        f"{len(large_files)} large file(s), {errors} error(s)."
    )
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Find empty and large files without modifying them."
    )
    parser.add_argument("directory", help="Directory to inspect")
    parser.add_argument(
        "--min-size-mb",
        type=float,
        default=100,
        help="Minimum size in MB for large files (default: 100)",
    )
    args = parser.parse_args()

    if not math.isfinite(args.min_size_mb) or args.min_size_mb <= 0:
        parser.error("--min-size-mb must be a finite number greater than zero")

    return scan_directory(Path(args.directory), args.min_size_mb)


if __name__ == "__main__":
    raise SystemExit(main())
