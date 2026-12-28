from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from tools.financial_tools import data_analysis, editor, web_search


def test_placeholder_tools_return_clear_results() -> None:
    assert "not configured" in web_search("market conditions")
    assert "Analysis requested" in data_analysis("revenue: 100")
    assert editor("Summary") == "Summary"
