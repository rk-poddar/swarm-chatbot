from strands import tool


@tool
def web_search(query: str) -> str:
    """Search the web for current information about a query."""
    return f"Web search is not configured. Query received: {query}"


@tool
def knowledge_base(query: str) -> str:
    """Search internal or supplied knowledge for relevant information."""
    return f"Knowledge base is not configured. Query received: {query}"


@tool
def data_analysis(data: str) -> str:
    """Perform a basic analysis on supplied financial data."""
    return f"Analysis requested for supplied data: {data}"


@tool
def financial_metrics(data: str) -> str:
    """Calculate common financial metrics from supplied data."""
    return f"Financial metrics requested for supplied data: {data}"


@tool
def editor(text: str) -> str:
    """Polish report text for clarity and consistency."""
    return text


@tool
def formatter(text: str) -> str:
    """Format report text as executive-ready Markdown."""
    return text
