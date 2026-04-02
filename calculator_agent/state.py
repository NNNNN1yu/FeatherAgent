"""
状态定义模块 - 定义 LangGraph Agent 在执行过程中维护的状态。
"""

import operator
from typing import Annotated
from typing_extensions import TypedDict
from langchain_core.messages import AnyMessage


class MessagesState(TypedDict):
    """Agent 状态，包含消息列表和 LLM 调用计数。

    Attributes:
        messages: 消息列表，使用 operator.add 将新消息追加到列表末尾。
        llm_calls: 记录本次对话中 LLM 被调用的总次数。
    """

    messages: Annotated[list[AnyMessage], operator.add]
    llm_calls: int
