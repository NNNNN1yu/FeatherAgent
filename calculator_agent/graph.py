"""
图构建模块 - 将节点和边组装成完整的 LangGraph Agent。

图结构:
  START → llm_call → (条件跳转) → tool_node → llm_call (循环)
                                ↘ END (无工具调用时)
"""

from typing import Literal
from langgraph.graph import StateGraph, START, END
from calculator_agent.state import MessagesState
from calculator_agent.nodes import llm_call, tool_node


def should_continue(state: MessagesState) -> Literal["tool_node", "__end__"]:
    """条件边：根据 LLM 是否发出工具调用来决定路由方向。

    Args:
        state: 当前 Agent 状态。

    Returns:
        - "tool_node": 若最后一条消息包含工具调用请求
        - END: 若无工具调用，直接结束并回复用户
    """
    messages = state["messages"]
    last_message = messages[-1]

    if last_message.tool_calls:
        return "tool_node"
    return END


def build_agent():
    """构建并编译 LangGraph Calculator Agent。

    Returns:
        编译好的 CompiledGraph 实例。
    """
    builder = StateGraph(MessagesState)

    # 添加节点
    builder.add_node("llm_call", llm_call)
    builder.add_node("tool_node", tool_node)

    # 添加边
    builder.add_edge(START, "llm_call")
    builder.add_conditional_edges(
        "llm_call",
        should_continue,
        ["tool_node", END],
    )
    builder.add_edge("tool_node", "llm_call")

    return builder.compile()


# 编译 Agent（供外部直接导入使用）
agent = build_agent()
