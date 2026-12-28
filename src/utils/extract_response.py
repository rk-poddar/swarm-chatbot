import re


_THINKING_BLOCK = re.compile(
    r"<thinking\b[^>]*>.*?</thinking\s*>",
    flags=re.IGNORECASE | re.DOTALL,
)
_UNCLOSED_THINKING_BLOCK = re.compile(
    r"<thinking\b[^>]*>.*\Z",
    flags=re.IGNORECASE | re.DOTALL,
)
_THINKING_TAG = re.compile(r"</?thinking\b[^>]*>", flags=re.IGNORECASE)


def extract_response(result) -> str:
    """Extract user-facing text from an agent or multi-agent result."""
    message = getattr(result, "message", None)
    if isinstance(message, dict):
        content = message.get("content", [])
    elif isinstance(message, list) and message:
        content = (
            message[-1].get("content", [])
            if isinstance(message[-1], dict)
            else []
        )
    else:
        results = getattr(result, "results", None)
        node_history = getattr(result, "node_history", [])
        if isinstance(results, dict):
            for node in reversed(node_history):
                node_result = results.get(getattr(node, "node_id", None))
                if node_result is None:
                    continue
                response = extract_response(
                    getattr(node_result, "result", node_result)
                )
                if response:
                    return response
        return ""

    text = [
        block["text"]
        for block in content
        if isinstance(block, dict)
        and isinstance(block.get("text"), str)
        and block["text"].strip()
    ]
    response = "\n".join(text)
    response = _THINKING_BLOCK.sub("", response)
    response = _UNCLOSED_THINKING_BLOCK.sub("", response)
    return _THINKING_TAG.sub("", response).strip()
