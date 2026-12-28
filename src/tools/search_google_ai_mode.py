import os

import serpapi
from dotenv import load_dotenv
from strands import tool


@tool
def search_google_ai_mode(
    query: str,
    location: str = "",
    gl: str = "",
    hl: str = "",
) -> str:
    """Search Google AI Mode and return its answer with source links.

    Args:
        query: Question or search phrase.
        location: Optional city or region for localized results.
        gl: Optional two-letter country code.
        hl: Optional language code.
    """
    if not query.strip():
        raise ValueError("The search query cannot be empty.")

    load_dotenv()
    api_key = os.getenv("SERPAPI_KEY")
    if not api_key:
        raise RuntimeError("Set SERPAPI_KEY in the environment to use web search.")

    params: dict[str, str | bool] = {
        "engine": "google_ai_mode",
        "q": query,
        "no_cache": True,
    }
    if location:
        params["location"] = location
    if gl:
        params["gl"] = gl
    if hl:
        params["hl"] = hl

    results = serpapi.Client(api_key=api_key, timeout=30).search(params).as_dict()
    if error := results.get("error"):
        raise RuntimeError(f"SerpApi search failed: {error}")

    answer = results.get("reconstructed_markdown")
    if not isinstance(answer, str) or not answer.strip():
        raise RuntimeError("SerpApi returned no Google AI Mode answer.")

    references = results.get("references", [])
    if isinstance(references, list):
        source_links = [
            f"- [{reference.get('title') or reference.get('source') or link}]({link})"
            for reference in references
            if isinstance(reference, dict)
            and isinstance((link := reference.get("link")), str)
            and link
        ]
    else:
        source_links = []

    if source_links:
        answer = f"{answer}\n\nSources:\n" + "\n".join(source_links)
    return answer
