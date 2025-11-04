# 🤖 Module 4: Agentic RAG

## 🎯 Module Overview

Welcome to **Agentic RAG**! Learn how to build autonomous AI agents that can reason, use tools, and work together to solve complex problems.

### What You'll Learn
- ✅ Agent fundamentals and architectures
- ✅ LangGraph for agent workflows
- ✅ Single-agent and multi-agent systems
- ✅ Agent communication and coordination
- ✅ Memory and state management
- ✅ Production-ready agentic patterns

### Prerequisites
- ✅ Module 1: Traditional RAG
- ✅ Module 2: Advanced RAG
- ✅ Module 3: Chain-of-Thought

### ⚠️ Required For
- **Project 2: MA-RAG** - 4 collaborative agents
- **Project 3: mRAG** - Self-training multi-agent system

---

## 📚 What are AI Agents?

### Definition

An **AI agent** is an autonomous system that can:
- 🎯 **Perceive**: Understand its environment and inputs
- 🧠 **Reason**: Decide what actions to take
- 🛠️ **Act**: Execute actions using tools
- 🔄 **Learn**: Improve from feedback

### Agent vs Traditional RAG

| Aspect | Traditional RAG | Agentic RAG |
|--------|----------------|-------------|
| **Control Flow** | Fixed pipeline | Dynamic decision-making |
| **Actions** | Retrieve → Generate | Can use multiple tools |
| **Reasoning** | Single-step | Multi-step, iterative |
| **Autonomy** | Follows script | Autonomous choices |
| **Adaptability** | Static | Adapts to context |

---

## 🏗️ Agent Architecture Components

### 1. Agent Core

```python
class Agent:
    def __init__(self, name, llm, tools):
        self.name = name
        self.llm = llm  # Language model for reasoning
        self.tools = tools  # Available actions
        self.memory = []  # Conversation/execution history

    def run(self, task):
        while not task_complete:
            # Perceive: Understand current state
            state = self.perceive()

            # Reason: Decide next action
            action = self.reason(state, task)

            # Act: Execute action
            result = self.act(action)

            # Update: Store in memory
            self.memory.append((action, result))

        return final_result
```

### 2. Perception

How agent understands its environment:
- Current task/question
- Available tools
- Memory of past actions
- External state (database, APIs, etc.)

### 3. Reasoning

Agent decides what to do:
- Use LLM with ReAct pattern
- Chain-of-Thought for complex decisions
- Plan multi-step actions
- Evaluate action outcomes

### 4. Action (Tools)

Tools an agent can use:
- **Search**: Vector database, web search
- **Compute**: Calculator, code execution
- **External**: APIs, databases, file systems
- **Internal**: Memory retrieval, sub-agent calls

### 5. Memory

Types of memory:
- **Short-term**: Current conversation
- **Long-term**: Past experiences, learned knowledge
- **Episodic**: Specific interaction history
- **Semantic**: General knowledge

---

## 🔄 ReAct Pattern (Reasoning + Acting)

### Concept

**ReAct** = **Re**asoning + **Act**ing

Agent alternates between:
1. **Thought**: Reason about what to do
2. **Action**: Execute a tool
3. **Observation**: See result
4. **Repeat** until task done

### Example

```
Task: "What's the population of the birthplace of Python's creator?"

Thought: I need to find who created Python first.
Action: search("Python programming language creator")
Observation: Guido van Rossum created Python

Thought: Now I need to find Guido van Rossum's birthplace
Action: search("Guido van Rossum birthplace")
Observation: Born in Haarlem, Netherlands

Thought: Finally, I need the population of Haarlem
Action: search("Haarlem Netherlands population")
Observation: Population is approximately 162,000

Thought: I now have all information to answer
Final Answer: Haarlem, Netherlands (birthplace of Python creator Guido van Rossum) has a population of approximately 162,000.
```

---

## 🌐 LangGraph: Agent Workflows

### What is LangGraph?

LangGraph is a framework for building stateful, multi-actor agents as **graphs**.

**Key Concepts:**
- **Nodes**: Agent actions or computations
- **Edges**: Transitions between nodes
- **State**: Shared data passed between nodes
- **Cycles**: Support for iterative workflows

### Simple LangGraph Example

```python
from langgraph.graph import StateGraph, END

# Define state
class AgentState(TypedDict):
    question: str
    context: List[str]
    answer: str

# Define graph
workflow = StateGraph(AgentState)

# Add nodes
workflow.add_node("retrieve", retrieve_documents)
workflow.add_node("generate", generate_answer)

# Add edges
workflow.set_entry_point("retrieve")
workflow.add_edge("retrieve", "generate")
workflow.add_edge("generate", END)

# Compile
app = workflow.compile()

# Run
result = app.invoke({"question": "What is RAG?"})
```

### Advanced: Conditional Routing

```python
def should_continue(state):
    \"\"\"Decide if we need more information\"\"\"
    if state["confidence"] > 0.8:
        return "generate"
    else:
        return "retrieve_more"

workflow.add_conditional_edges(
    "evaluate",
    should_continue,
    {
        "generate": "generate",
        "retrieve_more": "retrieve"
    }
)
```

---

## 👥 Multi-Agent Systems

### Why Multiple Agents?

**Advantages:**
- ✅ **Specialization**: Each agent excels at specific tasks
- ✅ **Modularity**: Easy to debug and improve
- ✅ **Scalability**: Distribute work across agents
- ✅ **Robustness**: Failure of one doesn't break system

### Common Multi-Agent Patterns

#### 1. Pipeline (Sequential)

```
Agent A → Agent B → Agent C → Result
```

Example: Planner → Executor → Verifier

#### 2. Hierarchical (Manager-Worker)

```
       Manager
      /   |   \
Worker1 Worker2 Worker3
```

Example: Coordinator → (Searcher, Reasoner, Writer)

#### 3. Collaborative (Peer-to-Peer)

```
Agent A ←→ Agent B ←→ Agent C
```

Example: Agents debate to reach consensus

#### 4. Competitive

```
Agent A \
Agent B  → Selector → Best Result
Agent C /
```

Example: Multiple agents propose solutions, best is chosen

---

## 💬 Agent Communication

### Message Passing

```python
class Message:
    def __init__(self, sender, receiver, content):
        self.sender = sender
        self.receiver = receiver
        self.content = content
        self.timestamp = time.time()

class MessageBroker:
    def __init__(self):
        self.messages = []

    def send(self, message):
        self.messages.append(message)

    def get_messages_for(self, agent_name):
        return [m for m in self.messages if m.receiver == agent_name]
```

### Shared Memory

```python
class SharedMemory:
    def __init__(self):
        self.data = {}

    def write(self, key, value, agent_name):
        self.data[key] = {
            "value": value,
            "author": agent_name,
            "timestamp": time.time()
        }

    def read(self, key):
        return self.data.get(key)
```

### Agent Coordination

```python
class Coordinator:
    def __init__(self, agents):
        self.agents = agents
        self.task_queue = []

    def assign_task(self, task):
        # Select best agent for task
        agent = self.select_agent(task)
        return agent.execute(task)

    def select_agent(self, task):
        # Choose based on agent capabilities
        for agent in self.agents:
            if agent.can_handle(task):
                return agent
```

---

## 🧠 Memory Management

### Types of Memory for Agents

#### 1. Conversation Memory

```python
from langchain.memory import ConversationBufferMemory

memory = ConversationBufferMemory()
memory.save_context(
    {"input": "What is RAG?"},
    {"output": "RAG is Retrieval-Augmented Generation..."}
)
```

#### 2. Entity Memory

```python
from langchain.memory import ConversationEntityMemory

# Remembers facts about entities
memory = ConversationEntityMemory()
# Automatically extracts and remembers:
# - "Python was created by Guido"
# - "Guido was born in Netherlands"
```

#### 3. Vector Store Memory

```python
from langchain.memory import VectorStoreRetrieverMemory

# Store all interactions in vector DB
memory = VectorStoreRetrieverMemory(
    retriever=vectorstore.as_retriever()
)
```

---

## 📋 Module Contents

### Notebook 1: Agent Basics
**File**: `1-AgentBasics.ipynb`
- What are agents?
- Simple ReAct agent
- Tool usage
- Agent loop

### Notebook 2: LangGraph Intro
**File**: `2-LangGraphIntro.ipynb`
- Graph-based workflows
- State management
- Conditional routing
- Cycles and iterations

### Notebook 3: Single Agent RAG
**File**: `3-SingleAgentRAG.ipynb`
- RAG agent with tools
- Dynamic retrieval
- Self-correction
- Memory integration

### Notebook 4: Multi-Agent Architecture
**File**: `4-MultiAgentArchitecture.ipynb`
- Multi-agent patterns
- Agent design principles
- Specialization strategies

### Notebook 5: Agent Communication
**File**: `5-AgentCommunication.ipynb`
- Message passing
- Shared state
- Coordination protocols

### Notebook 6: Agent Orchestration
**File**: `6-AgentOrchestration.ipynb`
- Manager-worker pattern
- Task distribution
- Result aggregation

### Notebook 7: Complete Agentic RAG
**File**: `7-AgenticRAGPipeline.ipynb`
- End-to-end multi-agent RAG
- Production patterns
- Error handling
- Monitoring

---

## 🏗️ Production Patterns

### Pattern 1: Autonomous RAG Agent

```python
class AutonomousRAGAgent:
    def __init__(self, vectorstore, llm):
        self.vectorstore = vectorstore
        self.llm = llm
        self.tools = [
            Tool(name="search", func=self.search),
            Tool(name="verify", func=self.verify)
        ]

    def run(self, question):
        # Agent decides when to retrieve
        while not done:
            thought = self.llm.generate("Next step?")

            if thought.action == "search":
                results = self.search(thought.query)
            elif thought.action == "answer":
                return thought.answer
```

### Pattern 2: Multi-Agent RAG

```python
class MultiAgentRAG:
    def __init__(self):
        self.planner = PlannerAgent()
        self.searcher = SearcherAgent()
        self.synthesizer = SynthesizerAgent()

    def answer(self, question):
        # Plan
        plan = self.planner.plan(question)

        # Execute searches
        results = []
        for step in plan.steps:
            result = self.searcher.search(step.query)
            results.append(result)

        # Synthesize
        answer = self.synthesizer.synthesize(question, results)
        return answer
```

---

## 📊 Evaluation

### Agent Performance Metrics

**1. Task Success Rate**
- Did agent complete the task?
- Correctly?

**2. Efficiency**
- Number of actions taken
- Time to completion
- Cost (API calls)

**3. Tool Usage**
- Are tools used appropriately?
- Unnecessary tool calls?

**4. Reasoning Quality**
- Logical thought process?
- Correct conclusions?

---

## 🛠️ Tools & Libraries

```bash
# Core
pip install langgraph langchain langchain-openai

# Agent frameworks
pip install autogen  # Microsoft AutoGen
pip install crewai   # CrewAI framework

# Utilities
pip install pydantic  # Data validation
```

---

## 📖 Key Papers

- **ReAct**: "ReAct: Synergizing Reasoning and Acting in LLMs" (Yao et al., 2022)
- **Agents**: "A Survey on Large Language Model based Agents" (Xi et al., 2023)
- **AutoGPT**: Autonomous agents with self-directed behavior
- **MetaGPT**: Multi-agent collaboration framework

---

## 🎓 Learning Path

1. **Read this README** thoroughly
2. **Complete notebooks 1-3** (basics, LangGraph, single agent)
3. **Build** your own agent with tools
4. **Complete notebooks 4-7** (multi-agent systems)
5. **Ready for Projects 2 & 3!**

---

## ❓ FAQ

**Q: When should I use agents vs regular RAG?**
A: Use agents when tasks require multi-step reasoning, tool use, or autonomous decision-making.

**Q: How many agents should I have?**
A: Start with 2-4 specialized agents. Too many creates complexity.

**Q: What's the difference between agents and chains?**
A: Chains are fixed sequences. Agents make dynamic decisions about what to do next.

**Q: Can agents work with local LLMs?**
A: Yes! Works with Llama, Mistral, etc. Larger models perform better.

---

## 🚀 Next Steps

After completing this module:

👉 **Project 2: MA-RAG** - Build collaborative multi-agent RAG
👉 **Project 3: mRAG** - Self-improving agents with RL

---

**Ready to build autonomous AI?** Open `1-AgentBasics.ipynb`! 🤖
