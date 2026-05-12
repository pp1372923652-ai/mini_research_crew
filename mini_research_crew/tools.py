from langchain.tools import tool
from duckduckgo_search import DDGS


@tool
def web_search(query: str) -> str:
    """搜索互联网，返回前5条结果的标题和摘要。"""
    with DDGS() as ddgs:
        results = list(ddgs.text(query, max_results=5))
    if not results:
        return "没有找到相关结果。"
    formatted = []
    for i, r in enumerate(results, 1):
        formatted.append(f"{i}. {r['title']}\n   {r['body']}\n   来源: {r['href']}")
    return "\n\n".join(formatted)
