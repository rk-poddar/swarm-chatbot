from strands import tool


@tool
def data_analysis(data: str) -> str:
    """Perform a basic analysis on supplied financial data."""
    return f"Analysis requested for supplied data: {data}"


@tool
def financial_metrics(data: str) -> str:
    """Calculate common financial metrics from supplied data."""
    return f"Financial metrics requested for supplied data: {data}"
