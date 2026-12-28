from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from tools.financial_tools import data_analysis, financial_metrics


def test_placeholder_tools_return_clear_results() -> None:
    assert "Analysis requested" in data_analysis("revenue: 100")
    assert "Financial metrics requested" in financial_metrics("revenue: 100")
