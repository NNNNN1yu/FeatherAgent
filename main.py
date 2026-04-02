"""
FeatherAgent 主入口 - 演示如何调用 Calculator Agent。

运行方式:
    python main.py

需要先在 .env 文件中设置 ANTHROPIC_API_KEY（或其他模型的密钥）。
"""

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from calculator_agent import agent


def run_example(question: str) -> None:
    """运行一个示例计算问题并打印结果。

    Args:
        question: 用户输入的计算问题（自然语言）
    """
    print(f"\n{'=' * 50}")
    print(f"问题: {question}")
    print("=" * 50)

    messages = [HumanMessage(content=question)]
    result = agent.invoke({"messages": messages})

    print(f"\n[共调用 LLM {result.get('llm_calls', 0)} 次]\n")
    print("对话记录:")
    for msg in result["messages"]:
        msg.pretty_print()


def main():
    # 加载 .env 文件中的环境变量
    load_dotenv()

    print("🪶  FeatherAgent - Calculator Agent Demo")
    print("   基于 LangGraph QuickStart 构建\n")

    # 运行示例
    examples = [
        "请计算 3 加 4",
        "12 乘以 7 等于多少？",
        "100 除以 4 的结果是什么？",
        "先把 5 和 6 相乘，再加上 10，结果是多少？",
    ]

    for question in examples:
        run_example(question)

    print(f"\n{'=' * 50}")
    print("所有示例运行完毕！")


if __name__ == "__main__":
    main()
