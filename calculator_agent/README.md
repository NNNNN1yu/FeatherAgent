# 🪶 FeatherAgent

> 一个基于 [LangGraph](https://docs.langchain.com/oss/python/langgraph) 构建的轻量级计算器 Agent 示例项目。
> 代码参考自 [LangGraph QuickStart](https://docs.langchain.com/oss/python/langgraph/quickstart)，结构遵循 [LangGraph Application Structure](https://docs.langchain.com/oss/python/langgraph/application-structure) 规范。

---

## 项目结构

```
FeatherAgent/
├── calculator_agent/       # Agent 核心包
│   ├── __init__.py         # 包入口，导出 agent
│   ├── tools.py            # 工具定义：add / multiply / divide
│   ├── state.py            # 状态定义：MessagesState
│   ├── nodes.py            # 节点定义：llm_call / tool_node
│   └── graph.py            # 图构建与编译：build_agent()
├── main.py                 # 运行入口，示例演示
├── langgraph.json          # LangGraph 部署配置文件
├── requirements.txt        # Python 依赖
├── .env.example            # 环境变量模板
└── README.md
```

---

## Agent 工作流程

```
START
  │
  ▼
llm_call ──── 有工具调用 ───► tool_node
  │                              │
  │◄─────────────────────────────┘
  │
  └──── 无工具调用 ───► END
```

- **`llm_call`**：调用 LLM，携带系统提示词和历史消息，LLM 决定是否调用工具。
- **`tool_node`**：执行 LLM 请求的工具（加法、乘法、除法），并将结果返回给 LLM。
- **条件边**：若 LLM 最后一条消息包含 `tool_calls`，跳转到 `tool_node`；否则结束。

---

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量

```bash
cp .env.example .env
# 编辑 .env，填入你的 ANTHROPIC_API_KEY
```

### 3. 运行 Agent

```bash
python main.py
```

**示例输出：**

```
🪶  FeatherAgent - Calculator Agent Demo

==================================================
问题: 请计算 3 加 4
==================================================

[共调用 LLM 2 次]

对话记录:
================================ Human Message =================================
请计算 3 加 4
================================== Ai Message ==================================
Tool Calls:
  add (call_xxx)
  Args:
    a: 3
    b: 4
================================= Tool Message =================================
7
================================== Ai Message ==================================
3 加 4 等于 7。
```

---

## 代码说明

### `calculator_agent/tools.py` — 工具定义

使用 `@tool` 装饰器将 Python 函数声明为 LangChain 工具：

```python
@tool
def add(a: int, b: int) -> int:
    """Adds `a` and `b`."""
    return a + b
```

### `calculator_agent/state.py` — 状态定义

使用 `TypedDict` 定义 Agent 状态，`Annotated[list, operator.add]` 确保消息追加而非替换：

```python
class MessagesState(TypedDict):
    messages: Annotated[list[AnyMessage], operator.add]
    llm_calls: int
```

### `calculator_agent/graph.py` — 图构建

使用 `StateGraph` 组装节点和边，`add_conditional_edges` 实现条件路由：

```python
builder.add_conditional_edges(
    "llm_call",
    should_continue,  # 路由函数
    ["tool_node", END],
)
```

---

## 可选：使用 LangGraph CLI 部署

```bash
# 安装 LangGraph CLI
pip install "langgraph-cli[inmem]"

# 启动本地开发服务
langgraph dev
```

`langgraph.json` 已配置好图的路径和环境变量加载方式，可直接使用。

---

## 扩展建议

- 添加更多数学工具（如 `sqrt`、`power`）
- 为 Agent 添加记忆（Memory/Checkpointer）
- 接入 OpenAI 或其他模型（修改 `MODEL_NAME` 即可）
- 使用 LangSmith 追踪 Agent 执行过程

---

## 参考资料

- [LangGraph 文档](https://docs.langchain.com/oss/python/langgraph)
- [LangGraph QuickStart](https://docs.langchain.com/oss/python/langgraph/quickstart)
- [LangGraph Application Structure](https://docs.langchain.com/oss/python/langgraph/application-structure)
