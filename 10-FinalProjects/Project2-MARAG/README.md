# 🎯 Final Project 2: MA-RAG
## Multi-Agent RAG via Collaborative Chain-of-Thought Reasoning

---

## 📄 Paper Information

**Title**: MA-RAG: Multi-Agent Retrieval-Augmented Generation via Collaborative Chain-of-Thought Reasoning
**Authors**: Thang Nguyen, Peter Chin, Yu-Wing Tai
**ArXiv**: [2505.20096](https://arxiv.org/abs/2505.20096)

---

## 🎯 Project Overview

**MA-RAG** is a multi-agent framework that orchestrates specialized AI agents to collaboratively solve complex information-seeking tasks through chain-of-thought reasoning.

### The Problem It Solves

**Traditional RAG Limitations:**
- ❌ **Monolithic**: Single retrieval step, no reasoning decomposition
- ❌ **Ambiguous Queries**: Struggles with unclear or complex questions
- ❌ **No Planning**: Direct retrieval without strategy
- ❌ **Black Box**: Can't explain reasoning process
- ❌ **Multi-Hop Failure**: Can't answer questions requiring multiple reasoning steps

**Example Problem:**
```
Question: "Which city hosted the Olympics in the year when the iPhone was first released?"

Traditional RAG Issues:
1. Query too complex for single retrieval
2. Needs to: Find iPhone release year → Find Olympics that year → Get host city
3. No clear plan for answering

MA-RAG Solution:
1. Planner: Break into subtasks
2. Step Definer: Define each step
3. Extractor: Retrieve information for each step
4. QA Agent: Synthesize final answer
```

---

## 🏗️ Architecture: Four Specialized Agents

### Agent 1: Planner Agent 🗺️

**Role**: Decomposes complex queries into subtasks

**Responsibilities:**
- Analyze the user question
- Identify what information is needed
- Create a step-by-step plan
- Handle query disambiguation

**Example:**
```
Input: "Which city hosted the Olympics in the year when the iPhone was first released?"

Planner Output:
{
  "subtasks": [
    {
      "id": 1,
      "task": "Find the year iPhone was first released"
    },
    {
      "id": 2,
      "task": "Find which city hosted the Olympics in that year",
      "depends_on": [1]
    }
  ],
  "reasoning": "Need temporal information first (iPhone year), then use it for Olympics query"
}
```

**Implementation Pattern:**
```python
class PlannerAgent:
    def __init__(self, llm):
        self.llm = llm
        self.system_prompt = """
        You are a planning agent. Your job is to:
        1. Analyze complex questions
        2. Break them into logical subtasks
        3. Identify dependencies between subtasks
        4. Create an execution plan

        Output format: JSON with subtasks and dependencies
        """

    def plan(self, query: str) -> Dict:
        prompt = f"""
        Question: {query}

        Create a step-by-step plan to answer this question.
        Think about:
        - What information do we need?
        - What order should we gather it?
        - Are there dependencies between steps?

        Return JSON plan.
        """

        plan = self.llm.generate(prompt)
        return self.parse_plan(plan)
```

---

### Agent 2: Step Definer Agent 📝

**Role**: Converts abstract subtasks into concrete retrieval queries

**Responsibilities:**
- Take each subtask from the plan
- Formulate specific search queries
- Define what constitutes a successful retrieval
- Provide context for extractors

**Example:**
```
Input Subtask: "Find the year iPhone was first released"

Step Definer Output:
{
  "query": "When was the first iPhone released? What year?",
  "alternative_queries": [
    "iPhone original release date",
    "First generation iPhone launch year"
  ],
  "expected_answer_type": "YEAR",
  "success_criteria": "Find specific year (YYYY format)"
}
```

**Implementation Pattern:**
```python
class StepDefinerAgent:
    def __init__(self, llm):
        self.llm = llm

    def define_step(self, subtask: Dict, context: Dict = None) -> Dict:
        prompt = f"""
        Subtask: {subtask['task']}
        Context from previous steps: {context}

        Define this step precisely:
        1. What exact query should be used for retrieval?
        2. What alternative phrasings might help?
        3. What type of answer are we looking for?
        4. How will we know if we found the right information?

        Return JSON with query details.
        """

        step_definition = self.llm.generate(prompt)
        return self.parse_definition(step_definition)
```

---

### Agent 3: Extractor Agent 🔍

**Role**: Retrieves relevant information for each defined step

**Responsibilities:**
- Execute retrieval queries
- Search across document collection
- Extract relevant passages
- Verify information quality

**Example:**
```
Input:
{
  "query": "When was the first iPhone released?",
  "expected_answer_type": "YEAR"
}

Extractor Output:
{
  "results": [
    {
      "text": "The iPhone was first released on June 29, 2007...",
      "source": "apple_history.txt",
      "confidence": 0.95
    }
  ],
  "extracted_answer": "2007",
  "verified": true
}
```

**Implementation Pattern:**
```python
class ExtractorAgent:
    def __init__(self, vector_db, llm):
        self.vector_db = vector_db
        self.llm = llm

    def extract(self, step_definition: Dict) -> Dict:
        # 1. Retrieve relevant documents
        query = step_definition['query']
        docs = self.vector_db.similarity_search(query, k=5)

        # Try alternative queries if needed
        if not self.is_satisfactory(docs, step_definition):
            for alt_query in step_definition['alternative_queries']:
                docs.extend(self.vector_db.similarity_search(alt_query, k=3))

        # 2. Extract specific information using LLM
        extraction_prompt = f"""
        Question: {query}
        Expected answer type: {step_definition['expected_answer_type']}

        Documents:
        {self.format_docs(docs)}

        Extract the specific information requested.
        Provide confidence score (0-1).
        """

        extraction = self.llm.generate(extraction_prompt)

        return {
            'results': docs,
            'extracted_answer': extraction['answer'],
            'confidence': extraction['confidence'],
            'verified': extraction['confidence'] > 0.8
        }
```

---

### Agent 4: QA Agent 💬

**Role**: Synthesizes final answer from all extracted information

**Responsibilities:**
- Combine information from all extraction steps
- Reason across multiple pieces of evidence
- Generate coherent final answer
- Provide reasoning chain and citations

**Example:**
```
Input:
{
  "original_question": "Which city hosted the Olympics in the year when the iPhone was first released?",
  "extractions": {
    "step_1": {"answer": "2007", "confidence": 0.95},
    "step_2": {"answer": "Beijing, China", "confidence": 0.92}
  }
}

QA Output:
{
  "answer": "Beijing, China hosted the 2008 Summer Olympics. However, the iPhone was released in 2007, so technically there were no Olympics in the iPhone release year. The 2008 Beijing Olympics were held the year after the iPhone's release.",
  "reasoning_chain": [
    "iPhone was released in 2007 (Step 1)",
    "Checked for Olympics in 2007: Winter Olympics in Turin (2006), Summer Olympics in Beijing (2008)",
    "Closest Olympics to iPhone release was Beijing 2008"
  ],
  "confidence": 0.88,
  "sources": [...]
}
```

**Implementation Pattern:**
```python
class QAAgent:
    def __init__(self, llm):
        self.llm = llm

    def synthesize_answer(self, question: str, extractions: Dict, plan: Dict) -> Dict:
        # Build reasoning chain
        reasoning_chain = self.build_reasoning_chain(plan, extractions)

        prompt = f"""
        Original Question: {question}

        Information gathered:
        {self.format_extractions(extractions)}

        Reasoning steps taken:
        {reasoning_chain}

        Now provide a comprehensive answer:
        1. Synthesize information from all steps
        2. Reason logically to the conclusion
        3. Cite sources
        4. Acknowledge any uncertainties or ambiguities

        Format:
        - Answer: [clear, direct answer]
        - Reasoning: [step-by-step logic]
        - Confidence: [0-1 score]
        - Sources: [citations]
        """

        response = self.llm.generate(prompt)
        return self.parse_response(response)
```

---

## 🔄 Collaborative Chain-of-Thought Process

### Full Workflow Example

```
┌─────────────────────────────────────────────────────────┐
│  USER QUERY                                             │
│  "Which city hosted the Olympics in the year when the   │
│   iPhone was first released?"                           │
└─────────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────────┐
│  PLANNER AGENT 🗺️                                       │
│                                                         │
│  Reasoning:                                             │
│  - Complex temporal query                               │
│  - Requires two pieces of information                   │
│  - Second depends on first                              │
│                                                         │
│  Plan:                                                  │
│  Step 1: Find iPhone release year                      │
│  Step 2: Find Olympics host for that year              │
└─────────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────────┐
│  STEP DEFINER AGENT 📝 (Step 1)                         │
│                                                         │
│  Subtask: "Find iPhone release year"                    │
│                                                         │
│  Defined as:                                            │
│  - Query: "When was the first iPhone released?"         │
│  - Alternatives: "iPhone original launch date"          │
│  - Expected type: YEAR (YYYY)                           │
│  - Success: Specific year found                         │
└─────────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────────┐
│  EXTRACTOR AGENT 🔍 (Step 1)                            │
│                                                         │
│  Retrieval:                                             │
│  - Vector search for "iPhone release"                   │
│  - Found 5 relevant documents                           │
│                                                         │
│  Extraction:                                            │
│  - "...first iPhone released on June 29, 2007..."       │
│  - Extracted: "2007"                                    │
│  - Confidence: 0.95 ✓                                   │
└─────────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────────┐
│  STEP DEFINER AGENT 📝 (Step 2)                         │
│                                                         │
│  Subtask: "Find Olympics host for that year"            │
│  Context: "Year = 2007"                                 │
│                                                         │
│  Defined as:                                            │
│  - Query: "Which city hosted the 2007 Olympics?"        │
│  - Alternatives: "2007 Olympic games location"          │
│  - Expected type: CITY                                  │
│  - Success: City name with country                      │
└─────────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────────┐
│  EXTRACTOR AGENT 🔍 (Step 2)                            │
│                                                         │
│  Retrieval:                                             │
│  - Vector search for "2007 Olympics"                    │
│  - Found documents about 2006 Turin, 2008 Beijing       │
│                                                         │
│  Extraction:                                            │
│  - "No Olympics held in 2007"                           │
│  - "2008 Summer Olympics: Beijing, China"               │
│  - Confidence: 0.92 ⚠️ (ambiguous)                      │
└─────────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────────┐
│  QA AGENT 💬                                            │
│                                                         │
│  Synthesis:                                             │
│  - iPhone released: 2007 ✓                              │
│  - Olympics in 2007: None found                         │
│  - Closest: Beijing 2008 (next year)                    │
│                                                         │
│  Final Answer:                                          │
│  "The iPhone was released in 2007. No Olympics were     │
│   held in 2007. The next Olympics were the 2008 Summer  │
│   Olympics, hosted by Beijing, China."                  │
│                                                         │
│  Reasoning Chain:                                       │
│  1. iPhone release year identified as 2007              │
│  2. Searched for 2007 Olympics                          │
│  3. Found no Olympics in 2007                           │
│  4. Clarified with closest Olympics (Beijing 2008)      │
│                                                         │
│  Confidence: 0.90                                       │
└─────────────────────────────────────────────────────────┘
```

---

## 🔑 Key Innovations

### 1. Modular Decomposition

Each agent has a **single responsibility**:
- ✅ Easier to debug (know which agent failed)
- ✅ Easier to improve (optimize each separately)
- ✅ Reusable (agents work for any query type)

### 2. Intermediate Reasoning Visibility

**Chain-of-Thought prompting** makes reasoning explicit:
```python
# Each agent explains its thinking
{
  "agent": "Planner",
  "reasoning": "This is a temporal query requiring two-step reasoning...",
  "action": "Create plan with 2 subtasks",
  "output": {...}
}
```

### 3. Error Recovery

Agents can retry or adjust:
```python
if extraction_confidence < 0.8:
    # Try alternative query
    # Or ask Planner to reformulate
    # Or request clarification from user
```

### 4. Collaborative Decision Making

Agents communicate and negotiate:
```python
# Extractor to QA Agent
{
  "extracted_info": "...",
  "confidence": 0.75,
  "issues": ["Information seems incomplete"],
  "suggestion": "May need additional retrieval step"
}
```

---

## 📁 Project Structure

```
Project2-MARAG/
├── README.md (this file)
│
├── notebooks/
│   ├── 1-PlannerAgent.ipynb
│   ├── 2-StepDefinerAgent.ipynb
│   ├── 3-ExtractorAgent.ipynb
│   ├── 4-QAAgent.ipynb
│   ├── 5-CollaborativeCoT.ipynb
│   ├── 6-MARAG-Pipeline.ipynb
│   └── 7-CompleteDemo.ipynb
│
├── app/
│   ├── main.py
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── planner.py
│   │   ├── step_definer.py
│   │   ├── extractor.py
│   │   └── qa_agent.py
│   ├── orchestrator.py                      # Coordinates agents
│   ├── memory.py                            # Shared memory for agents
│   ├── requirements.txt
│   └── config.yaml
│
└── tests/
    ├── test_agents.py
    └── test_pipeline.py
```

---

## 🚀 Getting Started

### Prerequisites

**Modules to Complete:**
- ✅ Module 3: Chain-of-Thought Reasoning
- ✅ Module 4: Agentic RAG & Multi-Agent Systems
- ✅ Module 1-2: Traditional and Advanced RAG

### Installation

```bash
pip install langchain langgraph langchain-openai
pip install chromadb faiss-cpu
pip install pydantic
```

### Quick Start

```python
from app.main import MARAG
from app.orchestrator import AgentOrchestrator

# Initialize MA-RAG
marag = MARAG(
    vector_db_path="./data/vector_db",
    llm_config={"model": "gpt-4", "temperature": 0}
)

# Add orchestrator
orchestrator = AgentOrchestrator(
    planner=marag.planner,
    step_definer=marag.step_definer,
    extractor=marag.extractor,
    qa_agent=marag.qa_agent
)

# Query
result = orchestrator.process_query(
    "Which city hosted the Olympics in the year when the iPhone was first released?"
)

print("Answer:", result['answer'])
print("Reasoning Chain:", result['reasoning_chain'])
print("Confidence:", result['confidence'])
```

---

## 📊 Evaluation Metrics

1. **Plan Quality**:
   - Subtask completeness: Are all necessary steps included?
   - Dependency accuracy: Are dependencies correct?
   - **Target**: >90% complete plans

2. **Extraction Accuracy**:
   - Information correctness per step
   - **Target**: >85% accuracy per step

3. **Final Answer Quality**:
   - Correctness: Is the final answer right?
   - Reasoning validity: Is the logic sound?
   - **Target**: >80% on multi-hop benchmarks (HotpotQA, 2WikimQA)

4. **Efficiency**:
   - Number of retrieval steps
   - Total latency
   - **Target**: <3 retrieval rounds, <10s total

---

## 🎓 Learning Objectives

By completing this project, you will:

1. ✅ Design multi-agent systems for complex tasks
2. ✅ Implement chain-of-thought reasoning
3. ✅ Orchestrate agent collaboration
4. ✅ Handle query decomposition and synthesis
5. ✅ Build production-ready multi-agent RAG

---

## 📚 Benchmarks

Test your MA-RAG on:
- **HotpotQA**: Multi-hop question answering
- **2WikimQA**: Wikipedia-based multi-hop QA
- **StrategyQA**: Questions requiring reasoning steps
- **NQ (Natural Questions)**: Open-domain QA

---

## 📖 References

- **Paper**: [MA-RAG: Multi-Agent RAG via Collaborative CoT](https://arxiv.org/abs/2505.20096)
- **LangGraph**: [Multi-Agent Systems](https://langchain-ai.github.io/langgraph/)
- **Chain-of-Thought**: [CoT Prompting](https://arxiv.org/abs/2201.11903)

---

**Ready to build intelligent multi-agent systems?** 🚀

Start with notebook **1-PlannerAgent.ipynb**!

