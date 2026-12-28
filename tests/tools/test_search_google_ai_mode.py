from pathlib import Path
import sys
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from tools.search_google_ai_mode import search_google_ai_mode


def test_search_returns_answer_and_reference_links() -> None:
    response = {
        "reconstructed_markdown": "Search answer",
        "references": [{"title": "Source", "link": "https://example.com"}],
    }

    with (
        patch.dict("os.environ", {"SERPAPI_KEY": "test-key"}, clear=True),
        patch("tools.search_google_ai_mode.load_dotenv"),
        patch("tools.search_google_ai_mode.serpapi.Client") as client,
    ):
        client.return_value.search.return_value.as_dict.return_value = response
        result = search_google_ai_mode("current topic", gl="us", hl="en")

    assert result == "Search answer\n\nSources:\n- [Source](https://example.com)"
    client.assert_called_once_with(api_key="test-key", timeout=30)
    client.return_value.search.assert_called_once_with(
        {
            "engine": "google_ai_mode",
            "q": "current topic",
            "no_cache": True,
            "gl": "us",
            "hl": "en",
        }
    )


def test_search_requires_api_key() -> None:
    with (
        patch.dict("os.environ", {}, clear=True),
        patch("tools.search_google_ai_mode.load_dotenv"),
        pytest.raises(RuntimeError, match="SERPAPI_KEY"),
    ):
        search_google_ai_mode("query")
