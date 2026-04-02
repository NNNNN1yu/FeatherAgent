"""
节点定义模块 - 定义 LangGraph 图中的各个节点函数。

节点是图的基本执行单元：
  - llm_call: LLM 推理节点，决定是否调用工具
  - tool_node: 工具执行节点，执行 LLM 请求的工具调用
"""

from langchain_core.messages import SystemMessage, ToolMessage
from calculator_agent.state import MessagesState
from calculator_agent.tools import tools_by_name, tools, create_model


# 初始化模型并绑定工具
_model = create_model()
model_with_tools = _model.bind_tools(tools)

SYSTEM_PROMPT = (
    "You are a helpful assistant tasked with performing arithmetic on a set of inputs. "
    "You have access to the following tools: add, multiply, divide. "
    "Always use the appropriate tool when asked to perform calculations."
)


def llm_call(state: MessagesState) -> dict:
    """LLM 推理节点：调用 LLM 判断是否需要使用工具。

    Args:
        state: 当前 Agent 状态，包含消息历史和调用次数。

    Returns:
        包含 LLM 回复消息和更新后调用计数的字典。
    """
    response = model_with_tools.invoke(
        [SystemMessage(content=SYSTEM_PROMPT)] + state["messages"]
    )
    return {
        "messages": [response],
        "llm_calls": state.get("llm_calls", 0) + 1,
    }


def tool_node(state: MessagesState) -> dict:
    """工具执行节点：执行 LLM 请求的所有工具调用并返回结果。

    Args:
        state: 当前 Agent 状态，最后一条消息应包含 tool_calls。

    Returns:
        包含所有工具返回消息的字典。
    """
    results = []
    last_message = state["messages"][-1]

    for tool_call in last_message.tool_calls:
        tool = tools_by_name[tool_call["name"]]
        try:
            observation = tool.invoke(tool_call["args"])
        except Exception as e:
            observation = f"工具调用出错: {str(e)}"
        results.append(
            ToolMessage(content=str(observation), tool_call_id=tool_call["id"])
        )

    return {"messages": results}
