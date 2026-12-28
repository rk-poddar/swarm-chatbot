import os
from pathlib import Path
import sys

from coverage import Coverage
import pytest


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = PROJECT_ROOT / "src"
TESTS_DIR = PROJECT_ROOT / "tests"
BUILD_DIR = PROJECT_ROOT / "build"
MINIMUM_COVERAGE = 80.0


def main() -> int:
    os.chdir(PROJECT_ROOT)
    sys.path.insert(0, str(SOURCE_DIR))
    sys.path.insert(0, str(PROJECT_ROOT))

    BUILD_DIR.mkdir(exist_ok=True)
    coverage = Coverage(
        data_file=str(BUILD_DIR / ".coverage"),
        source=["src"],
    )
    coverage.start()
    test_exit_code = pytest.main(["-q", str(TESTS_DIR)])
    coverage.stop()
    coverage.save()

    total_coverage = coverage.report(show_missing=True)
    html_dir = BUILD_DIR / "coverage_html"
    coverage.html_report(directory=str(html_dir))
    print(f"\nHTML coverage report: {html_dir / 'index.html'}")

    if test_exit_code != pytest.ExitCode.OK:
        return 1
    if total_coverage < MINIMUM_COVERAGE:
        print(
            f"Expected at least {MINIMUM_COVERAGE:.0f}% source coverage; "
            f"got {total_coverage:.2f}%.",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
