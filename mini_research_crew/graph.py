from langgraph.graph import StateGraph, END
from typing import TypedDict, List
from langchain_core.messages import BaseMessage
import json
from agents import create_planner, create_researcher, create_writer


class ResearchState(TypedDict):
    messages: List[BaseMessage]
    user_question: str
    plan: dict
    research_result: str
    final_report: str


def planner_node(state: ResearchState) -> ResearchState:
    """规划节点：将用户问题分解为子问题。"""
    planner = create_planner()
    response = planner(state)
    # 解析 JSON，失败时使用回退方案
    try:
        plan = json.loads(response.content)
    except Exception:
        plan = {
            "sub_questions": [{
                "question": state["user_question"],
                "search_queries": [state["user_question"]]
            }]
        }
    state["plan"] = plan
    return state


def researcher_node(state: ResearchState) -> ResearchState:
    """研究节点：根据计划执行搜索并汇总发现。"""
    researcher = create_researcher()
    # 将计划转化为消息传给研究员
    plan_text = json.dumps(state["plan"], ensure_ascii=False)
    input_messages = state["messages"] + [
        ("user", f"请根据以下研究计划执行搜索并总结发现：\n{plan_text}")
    ]
    result = researcher.invoke({"messages": input_messages})
    research_result = result["messages"][-1].content
    state["research_result"] = research_result
    return state


def writer_node(state: ResearchState) -> ResearchState:
    """撰写节点：根据研究发现生成最终报告。"""
    writer = create_writer()
    report = writer(state)
    state["final_report"] = report.content
    return state


def build_graph():
    """构建 LangGraph 状态图。"""
    builder = StateGraph(ResearchState)

    # 添加节点
    builder.add_node("planner", planner_node)
    builder.add_node("researcher", researcher_node)
    builder.add_node("writer", writer_node)

    # 设置边
    builder.set_entry_point("planner")
    builder.add_edge("planner", "researcher")
    builder.add_edge("researcher", "writer")
    builder.add_edge("writer", END)

    return builder.compile()
