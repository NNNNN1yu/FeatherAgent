"""
工具定义模块 - 定义 Agent 可以调用的算术工具函数。
"""

from langchain.tools import tool
from langchain.chat_models import init_chat_model
import os


def create_model():
    """根据环境变量初始化 LLM 模型，并绑定工具。"""
    model_name = os.getenv("MODEL_NAME", "claude-sonnet-4-6")
    model = init_chat_model(model_name, temperature=0)
    return model


@tool
def multiply(a: int, b: int) -> int:
    """将 `a` 和 `b` 相乘。

    Args:
        a: 第一个整数
        b: 第二个整数
    """
    return a * b


@tool
def add(a: int, b: int) -> int:
    """将 `a` 和 `b` 相加。

    Args:
        a: 第一个整数
        b: 第二个整数
    """
    return a + b


@tool
def divide(a: int, b: int) -> float:
    """将 `a` 除以 `b`。

    Args:
        a: 被除数（整数）
        b: 除数（整数），不能为 0
    """
    if b == 0:
        raise ValueError("除数不能为 0！")
    return a / b


# 工具列表与工具映射
tools = [add, multiply, divide]
tools_by_name = {t.name: t for t in tools}
