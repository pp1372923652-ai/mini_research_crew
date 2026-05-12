from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage
from langgraph.prebuilt import create_react_agent
from tools import web_search

# 初始化 LLM
llm_planner = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)
llm_researcher = ChatOpenAI(model="gpt-4o-mini", temperature=0.1)
llm_writer = ChatOpenAI(model="gpt-4o", temperature=0.4)


def create_planner():
    """创建规划 Agent，将用户问题分解为子问题和搜索查询。"""
    system = SystemMessage(content="""
    你是一个研究规划专家。收到用户的调研请求后，你需要：
    1. 将主题分解为3-5个关键子问题。
    2. 为每个子问题设计1-2个具体的网络搜索查询。
    输出格式必须为 JSON：
    {
      "sub_questions": [
        {
          "question": "子问题1",
          "search_queries": ["查询1", "查询2"]
        },
        ...
      ]
    }
    不要添加任何其他文字。
    """)
    return lambda state: llm_planner.invoke([system] + state["messages"])


def create_researcher():
    """创建研究员 Agent，使用 ReAct 模式执行搜索并汇总发现。"""
    return create_react_agent(
        model=llm_researcher,
        tools=[web_search],
        state_modifier=SystemMessage(content="""
        你是一位信息研究员。你会收到研究计划（包含搜索查询），请逐一执行搜索，
        并对每个搜索结果提取出与子问题最相关的关键事实（2-3句话）。
        最后将所有子问题的研究发现汇总成一个紧凑的"研究发现"章节，以 Markdown 列表形式呈现。
        务必在每条发现后注明来源 URL。
        """)
    )


def create_writer():
    """创建撰写 Agent，根据研究发现生成报告。"""
    def writer_node(state):
        # 从状态中获取研究发现和用户原始问题
        research_result = state["research_result"]
        user_question = state["user_question"]
        prompt = f"""
        你是专业报告撰写师。根据以下研究发现，撰写一份关于"{user_question}"的精简报告。
        要求：
        - 包含引言、主体（分点论述）、结论
        - 语言专业流畅
        - 引用来源时使用 [编号] 标注，并在文末列出参考文献

        研究发现：
        {research_result}
        """
        return llm_writer.invoke(prompt)
    return writer_node
