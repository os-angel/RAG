# 🧠 Module 3: Chain-of-Thought Reasoning

## 🎯 Module Overview

Welcome to **Chain-of-Thought (CoT) Reasoning**! This module teaches you how to make AI systems think step-by-step, which is **essential** for building multi-agent RAG systems.

### What You'll Learn
- ✅ Chain-of-Thought prompting fundamentals
- ✅ Multi-step reasoning patterns
- ✅ Integrating CoT with RAG
- ✅ Collaborative CoT for multi-agent systems
- ✅ Verification and self-consistency techniques

### Prerequisites
- ✅ Module 1: Traditional RAG
- ✅ Module 2: Advanced RAG

### ⚠️ Required For
- **Project 2: MA-RAG** - Multi-agent collaborative reasoning
- **Project 3: mRAG** - Self-improving agents

---

## 📚 What is Chain-of-Thought?

### The Problem

Traditional prompting gives direct answers without showing reasoning:

```
Question: "Roger has 5 tennis balls. He buys 2 more cans of 3 balls each. How many balls does he have?"

Direct Answer: "11 balls" ❌ (Wrong, no reasoning shown)
```

### The Solution: Chain-of-Thought

CoT prompting makes the model **show its work**:

```
Question: "Roger has 5 tennis balls. He buys 2 more cans of 3 balls each. How many balls does he have?"

CoT Answer:
"Let me think step by step:
1. Roger starts with 5 tennis balls
2. He buys 2 cans of tennis balls
3. Each can has 3 balls
4. So he buys 2 × 3 = 6 new balls
5. Total: 5 + 6 = 11 balls

Answer: 11 balls" ✅ (Correct with reasoning!)
```

---

## 🔑 Why CoT Matters for RAG

### Traditional RAG Limitations:

❌ **Black Box**: No visibility into reasoning
❌ **Single-Step**: Can't solve complex questions
❌ **No Verification**: Hard to debug wrong answers
❌ **Poor for Math/Logic**: Struggles with multi-step problems

### CoT + RAG Benefits:

✅ **Transparent**: See how answer was derived
✅ **Multi-Hop**: Can chain multiple retrievals
✅ **Debuggable**: Identify where reasoning failed
✅ **Better Accuracy**: Especially for complex questions
✅ **Multi-Agent Ready**: Agents can share reasoning steps

---

## 🧩 CoT Techniques

### 1. Zero-Shot CoT

**Concept**: Just add "Let's think step by step"

```python
# Without CoT
prompt = f"Question: {question}\nAnswer:"

# With Zero-Shot CoT
prompt = f"Question: {question}\nLet's think step by step.\nAnswer:"
```

**Benefits:**
- No examples needed
- Works with any question
- Simple to implement

### 2. Few-Shot CoT

**Concept**: Show examples of step-by-step reasoning

```python
prompt = f"""
Question: If you have 3 apples and buy 2 more, how many do you have?
Reasoning:
1. Start with 3 apples
2. Buy 2 more apples
3. Total = 3 + 2 = 5 apples
Answer: 5 apples

Question: {user_question}
Reasoning:
"""
```

**Benefits:**
- More reliable than zero-shot
- Can guide reasoning style
- Better for complex domains

### 3. Self-Consistency CoT

**Concept**: Generate multiple reasoning paths, pick most common answer

```python
def self_consistency_cot(question, n_paths=5):
    answers = []

    for i in range(n_paths):
        # Generate reasoning path with temperature > 0
        reasoning = llm.generate(
            f"{question}\nLet's think step by step.",
            temperature=0.7
        )
        answer = extract_final_answer(reasoning)
        answers.append(answer)

    # Return most common answer
    return most_common(answers)
```

**Benefits:**
- More robust
- Reduces errors
- Self-verification

---

## 🔗 CoT for Multi-Hop RAG

### The Multi-Hop Problem

Some questions need multiple retrieval steps:

```
Question: "What's the capital of the country where the 2024 Olympics were held?"

Needs 2 steps:
Step 1: Find where 2024 Olympics were held → "Paris, France"
Step 2: Find capital of France → "Paris"
```

### CoT + RAG Solution

```python
def multi_hop_cot_rag(question):
    # Step 1: Break down question
    decomposition = llm.generate(f"""
    Question: {question}

    Break this into sub-questions that can be answered sequentially:
    """)

    # Step 2: Answer each sub-question with retrieval
    sub_answers = []
    for sub_q in decomposition.sub_questions:
        # Retrieve relevant docs
        docs = vectorstore.search(sub_q)

        # Answer with CoT
        answer = llm.generate(f"""
        Context: {docs}
        Question: {sub_q}
        Let's reason step by step:
        """)
        sub_answers.append(answer)

    # Step 3: Synthesize final answer
    final = llm.generate(f"""
    Sub-questions and answers:
    {sub_answers}

    Original question: {question}

    Now synthesize the final answer:
    """)

    return final
```

---

## 🤝 Collaborative CoT (Multi-Agent)

### Concept

Multiple agents share reasoning steps to solve complex problems together.

### Example: Planning Agent + Execution Agent

```python
class PlannerAgent:
    def plan(self, task):
        return llm.generate(f"""
        Task: {task}

        Create a step-by-step plan. Think carefully:
        1. What information do we need?
        2. What order should we gather it?
        3. How do we synthesize the answer?

        Plan:
        """)

class ExecutorAgent:
    def execute(self, plan, step):
        return llm.generate(f"""
        Overall plan: {plan}

        Current step: {step}

        Execute this step. Show your reasoning:
        """)

# Collaboration
task = "Find the population of the birthplace of the Python creator"
plan = planner.plan(task)
results = [executor.execute(plan, step) for step in plan.steps]
```

---

## 📋 Module Contents

### Notebook 1: CoT Basics
**File**: `1-CoTBasics.ipynb`

**Topics:**
- Zero-shot CoT implementation
- Few-shot CoT with examples
- Extracting reasoning chains
- Comparing CoT vs direct prompting

### Notebook 2: Reasoning Patterns
**File**: `2-ReasoningPatterns.ipynb`

**Topics:**
- Deductive reasoning
- Inductive reasoning
- Analogical reasoning
- Causal reasoning
- Mathematical reasoning

### Notebook 3: Multi-Step Reasoning
**File**: `3-MultiStepReasoning.ipynb`

**Topics:**
- Problem decomposition
- Sequential reasoning
- Parallel reasoning paths
- Reasoning verification

### Notebook 4: CoT with RAG
**File**: `4-CoTWithRAG.ipynb`

**Topics:**
- Retrieval-augmented reasoning
- Multi-hop question answering
- Integrating retrieval into reasoning chains
- Verifying reasoning with retrieved facts

### Notebook 5: Collaborative CoT
**File**: `5-CollaborativeCoT.ipynb`

**Topics:**
- Multi-agent reasoning
- Shared reasoning states
- Agent communication patterns
- Reasoning synthesis

---

## 🏗️ Implementation Patterns

### Pattern 1: Simple CoT RAG

```python
def cot_rag(question, vectorstore):
    # 1. Initial retrieval
    docs = vectorstore.search(question, k=3)

    # 2. Reason with CoT
    response = llm.generate(f"""
    Context:
    {format_docs(docs)}

    Question: {question}

    Let's think through this step by step:
    1. What does the context tell us?
    2. What do we need to infer?
    3. What's the logical conclusion?

    Answer:
    """)

    return response
```

### Pattern 2: Iterative CoT RAG

```python
def iterative_cot_rag(question, vectorstore, max_iterations=3):
    reasoning_chain = []

    for i in range(max_iterations):
        # Retrieve based on current understanding
        query = question if i == 0 else reasoning_chain[-1].next_question
        docs = vectorstore.search(query)

        # Reason about retrieved info
        step = llm.generate(f"""
        Previous reasoning: {reasoning_chain}
        New context: {docs}

        Continuing our reasoning:
        - What did we learn?
        - What do we still need to know?
        - Can we answer now, or do we need more info?

        Next step:
        """)

        reasoning_chain.append(step)

        if step.has_final_answer:
            break

    return synthesize_answer(reasoning_chain)
```

---

## 📊 Evaluation

### Metrics for CoT Quality

**1. Reasoning Validity**
- Are logical steps correct?
- Do conclusions follow from premises?

**2. Completeness**
- Are all necessary steps included?
- No skipped reasoning?

**3. Factual Accuracy**
- Are retrieved facts used correctly?
- No hallucinated information?

**4. Coherence**
- Does reasoning flow logically?
- Easy to follow?

---

## 🛠️ Tools & Libraries

```bash
pip install langchain langchain-openai
pip install guidance  # For structured generation
pip install dspy-ai   # For optimizing CoT prompts
```

---

## 📖 Key Papers

- **Original CoT**: "Chain-of-Thought Prompting Elicits Reasoning in LLMs" (Wei et al., 2022)
- **Self-Consistency**: "Self-Consistency Improves CoT Reasoning" (Wang et al., 2022)
- **Least-to-Most**: "Least-to-Most Prompting" (Zhou et al., 2022)
- **Tree of Thoughts**: "Tree of Thoughts: Deliberate Problem Solving" (Yao et al., 2023)

---

## 🎓 Learning Path

1. **Read this README** completely
2. **Work through notebooks 1-3** (basics, patterns, multi-step)
3. **Practice** with your own reasoning problems
4. **Complete notebooks 4-5** (RAG integration, collaboration)
5. **Ready for Module 4** (Agentic RAG)
6. **Ready for Projects 2 & 3** (MA-RAG, mRAG)

---

## ❓ Common Questions

**Q: When should I use CoT?**
A: For any question requiring reasoning, math, or multi-step thinking. Especially critical for complex RAG queries.

**Q: Does CoT work with all LLMs?**
A: Best with larger models (GPT-3.5+, Claude, Llama 70B+). Smaller models struggle.

**Q: How much does CoT slow down responses?**
A: 2-5x longer generation, but accuracy improves significantly.

**Q: Can I use CoT with streaming?**
A: Yes! Stream the reasoning process for better UX.

---

## 🚀 Next Steps

After mastering CoT:

👉 **Module 4: Agentic RAG** - Build multi-agent systems with CoT
👉 **Project 2: MA-RAG** - Collaborative multi-agent reasoning
👉 **Project 3: mRAG** - Self-improving agents with CoT

---

**Ready to make AI think step-by-step?** Open `1-CoTBasics.ipynb`! 🧠
