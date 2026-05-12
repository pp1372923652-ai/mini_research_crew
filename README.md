# Mini Research Crew

基于 LangGraph 的多 Agent 研究助手，自动完成从问题分解、网络搜索到报告撰写的全流程。

## 工作流程

```
用户提问 → Planner（规划） → Researcher（搜索） → Writer（撰写） → 输出报告
```

## 项目结构

```
mini_research_crew/
├── main.py              # 主入口
├── agents.py            # Agent 定义（Planner / Researcher / Writer）
├── tools.py             # DuckDuckGo 搜索工具
├── graph.py             # LangGraph 状态图
├── requirements.txt     # 依赖
└── README.md
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 设置 API Key

```bash
export OPENAI_API_KEY="your-api-key"
```

### 3. 运行

```bash
python main.py
```

## Agent 说明

| Agent | 模型 | 职责 |
|-------|------|------|
| Planner | gpt-4o-mini | 将问题分解为 3-5 个子问题，生成搜索查询 |
| Researcher | gpt-4o-mini | 执行搜索，提取关键事实并汇总 |
| Writer | gpt-4o | 根据研究结果撰写结构化报告 |

## 示例

```
输入：2025年自动驾驶行业的技术趋势与市场展望

输出：
- 研究规划：分解为 4 个子问题
- 研究发现：搜索并汇总 8 条相关信息
- 最终报告：包含引言、主体、结论的完整报告
```

## 依赖

- langgraph
- langchain
- langchain-openai
- duckduckgo-search
- openai
