from orchestrator import create_swarm
from utils import extract_response


def run_swarm(query: str):
    result = create_swarm()(query)
    node_history = getattr(result, "node_history", [])
    path = [getattr(node, "node_id", str(node)) for node in node_history]
    final_response = extract_response(result)
    if final_response:
        print(f"Final result: {final_response}")
    else:
        print("Final result: No response was returned by the Swarm.")
    print(f"Collaboration path: {path}")
    return result


if __name__ == "__main__":
    run_swarm(
        "Compare Q2 and Q3: revenue grew from $1.2M to $1.5M, cost of goods sold rose from $480K to $570K, operating expenses increased from $500K to $540K, and net income changed from $160K to $240K. Calculate QoQ changes and margins, then write an executive summary."
    )
