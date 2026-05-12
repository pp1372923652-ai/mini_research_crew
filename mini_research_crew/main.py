from graph import build_graph
from langchain_core.messages import HumanMessage


def run_research(question: str):
    """运行研究流程。"""
    graph = build_graph()

    initial_state = {
        "messages": [HumanMessage(content=question)],
        "user_question": question,
        "plan": {},
        "research_result": "",
        "final_report": ""
    }

    final_state = graph.invoke(initial_state)

    print("\n======== 研究规划 ========")
    print(final_state["plan"])
    print("\n======== 研究发现 ========")
    print(final_state["research_result"])
    print("\n======== 最终报告 ========")
    print(final_state["final_report"])


if __name__ == "__main__":
    run_research("2025年自动驾驶行业的技术趋势与市场展望")
