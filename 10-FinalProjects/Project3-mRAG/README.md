# 🎯 Final Project 3: mRAG
## Multi-Agent RAG with Self-Training & Reward-Guided Optimization

---

## 📄 Paper Information

**Title**: CIIR@LiveRAG 2025: Optimizing Multi-Agent Retrieval Augmented Generation through Self-Training
**Authors**: Alireza Salemi, Mukta Maddipatla, Hamed Zamani
**ArXiv**: [2506.10844](https://arxiv.org/abs/2506.10844)
**Event**: SIGIR 2025 LiveRAG Competition

---

## 🎯 Project Overview

**mRAG** is a multi-agent RAG framework that uses **self-training with reward-guided trajectory sampling** to continuously improve agent collaboration and response quality.

### The Evolution: From MA-RAG to mRAG

| Aspect | MA-RAG (Project 2) | mRAG (Project 3) |
|--------|-------------------|------------------|
| **Agents** | Fixed behavior | Learn and improve |
| **Optimization** | Manual prompt engineering | Automated self-training |
| **Quality** | Static | Continuously improving |
| **Feedback** | None | Reward-based |
| **Adaptation** | Limited | Dynamic |

### The Problem It Solves

**MA-RAG Limitations:**
- ❌ **Static Agents**: No learning from mistakes
- ❌ **Manual Tuning**: Requires constant prompt refinement
- ❌ **No Feedback Loop**: Can't improve over time
- ❌ **Suboptimal Collaboration**: Agents don't learn to work together better

**mRAG Innovations:**
- ✅ **Self-Training**: Agents learn from successful trajectories
- ✅ **Reward Guided**: Optimize based on outcome quality
- ✅ **Adaptive**: Improves with more queries
- ✅ **Autonomous**: Minimal human intervention needed

---

## 🏗️ Architecture: Four Learning Agents

### Agent Roles (Similar to MA-RAG):

1. **Planner Agent**: Query decomposition and planning
2. **Searcher Agent**: Information retrieval
3. **Reasoner Agent**: Logic and inference
4. **Coordinator Agent**: Orchestration and final synthesis

### Key Difference: Agents Learn!

```python
# Traditional Agent (MA-RAG)
class PlannerAgent:
    def plan(self, query):
        # Fixed prompt, static behavior
        return llm.generate(fixed_prompt + query)

# Learning Agent (mRAG)
class LearningPlannerAgent:
    def __init__(self):
        self.trajectory_memory = []  # Stores successful plans
        self.reward_model = RewardModel()

    def plan(self, query):
        # Generate multiple candidate plans
        candidates = self.generate_candidates(query)

        # Score each using learned preferences
        scored = [(plan, self.score(plan)) for plan in candidates]

        # Return best
        return max(scored, key=lambda x: x[1])[0]

    def learn(self, trajectory, outcome_reward):
        """Learn from this execution."""
        if outcome_reward > threshold:
            self.trajectory_memory.append(trajectory)
            self.update_weights(trajectory, outcome_reward)
```

---

## 🎖️ Reward System

### What is a Reward?

A **reward** is a numerical score (0-1) indicating how good an answer is.

### Reward Components:

#### 1. **Answer Quality Reward**
```python
def answer_quality_reward(answer: str, ground_truth: str = None) -> float:
    """
    Measure answer quality.

    Factors:
    - Correctness (if ground truth available)
    - Completeness
    - Coherence
    - Citation quality
    """
    scores = []

    # Correctness (if we have ground truth)
    if ground_truth:
        correctness = semantic_similarity(answer, ground_truth)
        scores.append(correctness * 0.4)  # 40% weight

    # Completeness (does it address all parts of query?)
    completeness = check_completeness(answer, query_aspects)
    scores.append(completeness * 0.3)  # 30% weight

    # Coherence (is it well-formed?)
    coherence = llm_judge_coherence(answer)
    scores.append(coherence * 0.2)  # 20% weight

    # Citations (are sources provided?)
    has_citations = check_citations(answer)
    scores.append(has_citations * 0.1)  # 10% weight

    return sum(scores)
```

#### 2. **Efficiency Reward**
```python
def efficiency_reward(trajectory: Dict) -> float:
    """
    Reward efficiency in reaching answer.

    Factors:
    - Number of retrieval steps (fewer = better)
    - Time taken (faster = better)
    - Redundant retrievals (fewer = better)
    """
    num_steps = len(trajectory['steps'])
    time_taken = trajectory['time']

    # Penalize excessive steps
    step_score = max(0, 1 - (num_steps - 3) * 0.1)

    # Penalize slow execution
    time_score = max(0, 1 - (time_taken - 5) * 0.05)

    # Check for redundancy
    redundancy_penalty = count_redundant_retrievals(trajectory)

    return (step_score + time_score) / 2 - redundancy_penalty
```

#### 3. **Collaboration Reward**
```python
def collaboration_reward(agent_interactions: List[Dict]) -> float:
    """
    Reward effective agent collaboration.

    Factors:
    - Information sharing quality
    - Minimal unnecessary communication
    - Clear handoffs between agents
    """
    # Quality of information passed between agents
    info_quality = 0
    for interaction in agent_interactions:
        if interaction['info_used_by_next_agent']:
            info_quality += 1

    info_quality /= len(agent_interactions)

    # Penalize excessive back-and-forth
    communication_efficiency = 1 / (1 + len(agent_interactions) * 0.1)

    return (info_quality + communication_efficiency) / 2
```

#### 4. **Total Reward**
```python
def compute_total_reward(trajectory: Dict, answer: str) -> float:
    """Combine all reward components."""
    r_quality = answer_quality_reward(answer)
    r_efficiency = efficiency_reward(trajectory)
    r_collaboration = collaboration_reward(trajectory['interactions'])

    # Weighted combination
    total = (
        r_quality * 0.6 +        # Quality most important
        r_efficiency * 0.25 +    # Efficiency matters
        r_collaboration * 0.15   # Collaboration helps
    )

    return total
```

---

## 🔄 Self-Training Loop

### How mRAG Improves Over Time

```
┌────────────────────────────────────────────────────────┐
│                SELF-TRAINING CYCLE                     │
└────────────────────────────────────────────────────────┘

    ┌───────────────┐
    │  1. EXECUTE   │ ──→ Process query with current agents
    └───────────────┘
           │
           ↓
    ┌───────────────┐
    │  2. EVALUATE  │ ──→ Compute reward for this trajectory
    └───────────────┘
           │
           ↓
    ┌───────────────┐
    │ 3. STORE      │ ──→ Save if reward > threshold
    └───────────────┘
           │
           ↓
    ┌───────────────┐
    │ 4. LEARN      │ ──→ Update agent behaviors
    └───────────────┘
           │
           ↓
    ┌───────────────┐
    │ 5. IMPROVE    │ ──→ Better performance on next query
    └───────────────┘
           │
           └──────────────────┐
                             ↓
                        (Repeat)
```

### Implementation:

```python
class SelfTrainingLoop:
    def __init__(self, agents, reward_model, memory_size=1000):
        self.agents = agents
        self.reward_model = reward_model
        self.trajectory_memory = []
        self.memory_size = memory_size

    def process_query(self, query: str) -> Dict:
        """
        Process query and learn from execution.
        """
        # 1. Execute with current agents
        trajectory = self.execute(query)
        answer = trajectory['final_answer']

        # 2. Evaluate quality
        reward = self.reward_model.compute_reward(trajectory, answer)

        # 3. Store if good
        if reward > 0.7:  # Threshold for "good" trajectories
            self.store_trajectory(trajectory, reward)

        # 4. Learn periodically
        if len(self.trajectory_memory) % 10 == 0:
            self.train_step()

        # 5. Return result
        return {
            'answer': answer,
            'reward': reward,
            'trajectory': trajectory
        }

    def execute(self, query: str) -> Dict:
        """Execute query through all agents."""
        # Initialize trajectory
        trajectory = {
            'query': query,
            'steps': [],
            'interactions': [],
            'start_time': time.time()
        }

        # 1. Planner creates plan
        plan = self.agents['planner'].plan(query)
        trajectory['steps'].append({
            'agent': 'planner',
            'action': 'plan',
            'output': plan
        })

        # 2. Searcher retrieves for each step
        for substep in plan['substeps']:
            search_results = self.agents['searcher'].search(substep)
            trajectory['steps'].append({
                'agent': 'searcher',
                'action': 'search',
                'input': substep,
                'output': search_results
            })

        # 3. Reasoner processes information
        reasoning = self.agents['reasoner'].reason(
            query, plan, search_results
        )
        trajectory['steps'].append({
            'agent': 'reasoner',
            'action': 'reason',
            'output': reasoning
        })

        # 4. Coordinator synthesizes answer
        answer = self.agents['coordinator'].synthesize(
            query, reasoning, search_results
        )
        trajectory['steps'].append({
            'agent': 'coordinator',
            'action': 'synthesize',
            'output': answer
        })

        trajectory['final_answer'] = answer
        trajectory['end_time'] = time.time()
        trajectory['time'] = trajectory['end_time'] - trajectory['start_time']

        return trajectory

    def store_trajectory(self, trajectory: Dict, reward: float):
        """Store successful trajectory for learning."""
        self.trajectory_memory.append({
            'trajectory': trajectory,
            'reward': reward,
            'timestamp': time.time()
        })

        # Limit memory size (keep best trajectories)
        if len(self.trajectory_memory) > self.memory_size:
            self.trajectory_memory.sort(key=lambda x: x['reward'], reverse=True)
            self.trajectory_memory = self.trajectory_memory[:self.memory_size]

    def train_step(self):
        """
        Training step: Learn from stored trajectories.
        """
        if len(self.trajectory_memory) < 10:
            return  # Need minimum data

        # Sample high-reward trajectories
        high_reward_samples = [
            t for t in self.trajectory_memory
            if t['reward'] > 0.8
        ]

        if not high_reward_samples:
            return

        # Update each agent
        for agent_name, agent in self.agents.items():
            # Extract relevant steps for this agent
            agent_steps = self.extract_agent_steps(
                high_reward_samples,
                agent_name
            )

            # Fine-tune or update prompts
            agent.learn_from_examples(agent_steps)

        print(f"✅ Training step completed. Learned from {len(high_reward_samples)} trajectories.")
```

---

## 🎯 Reward-Guided Trajectory Sampling

### The Challenge

Not all ways of solving a query are equally good. We want agents to learn the **best** ways.

### Solution: Trajectory Sampling with Rewards

**Idea**: Generate multiple ways to answer, keep the best ones.

```python
class TrajectoryOptimizer:
    def optimize_plan(self, query: str, num_samples: int = 5) -> Dict:
        """
        Generate multiple plans, select best based on predicted reward.
        """
        # 1. Generate candidate plans
        candidate_plans = []
        for _ in range(num_samples):
            plan = self.planner.plan(query, temperature=0.8)  # Some randomness
            candidate_plans.append(plan)

        # 2. Execute each plan (or predict reward without executing)
        plan_rewards = []
        for plan in candidate_plans:
            # Fast reward prediction (without full execution)
            predicted_reward = self.reward_predictor.predict(query, plan)
            plan_rewards.append((plan, predicted_reward))

        # 3. Select best plan
        best_plan = max(plan_rewards, key=lambda x: x[1])

        return best_plan[0]

    def learn_reward_predictor(self):
        """
        Train a model to predict reward without executing.
        This speeds up sampling.
        """
        # Use historical trajectories
        X = []  # Features: query + plan
        y = []  # Actual rewards

        for traj in self.trajectory_memory:
            features = self.extract_features(
                traj['trajectory']['query'],
                traj['trajectory']['steps'][0]['output']  # plan
            )
            X.append(features)
            y.append(traj['reward'])

        # Train predictor (e.g., small neural network)
        self.reward_predictor.fit(X, y)
```

---

## 📊 Learning Metrics

### Track Improvement Over Time

```python
class MetricsTracker:
    def __init__(self):
        self.metrics_history = []

    def track(self, iteration: int, metrics: Dict):
        """Track metrics at each iteration."""
        self.metrics_history.append({
            'iteration': iteration,
            'avg_reward': metrics['avg_reward'],
            'avg_answer_quality': metrics['answer_quality'],
            'avg_efficiency': metrics['efficiency'],
            'success_rate': metrics['success_rate']
        })

    def plot_improvement(self):
        """Visualize learning progress."""
        iterations = [m['iteration'] for m in self.metrics_history]
        rewards = [m['avg_reward'] for m in self.metrics_history]

        plt.plot(iterations, rewards)
        plt.xlabel('Training Iterations')
        plt.ylabel('Average Reward')
        plt.title('mRAG Learning Progress')
        plt.show()

        print(f"Improvement: {rewards[-1] - rewards[0]:.2f}")
```

---

## 🆚 Comparison: MA-RAG vs mRAG

### Example Scenario

**Query**: "What is the capital of the country that hosted the 2016 Olympics?"

#### MA-RAG (Static, Project 2):
```
Iteration 1:
- Plan: [Step 1: Find 2016 Olympics, Step 2: Find capital]
- Execution: Correct
- Reward: 0.85

Iteration 100:
- Plan: [Same approach]
- Execution: Same performance
- Reward: 0.85  (No improvement)
```

#### mRAG (Learning, Project 3):
```
Iteration 1:
- Plan: [Step 1: Find 2016 Olympics, Step 2: Find capital]
- Execution: Correct but slow
- Reward: 0.85

Iteration 50:
- Learned: Can combine steps more efficiently
- Plan: [Single step: "2016 Olympics host capital"]
- Execution: Faster, still correct
- Reward: 0.92

Iteration 100:
- Learned: Best search queries for Olympics questions
- Plan: [Optimized query formulation]
- Execution: Faster + more accurate
- Reward: 0.96  (Significant improvement!)
```

---

## 📁 Project Structure

```
Project3-mRAG/
├── README.md (this file)
│
├── notebooks/
│   ├── 1-AgentArchitecture.ipynb
│   ├── 2-RewardSystem.ipynb
│   ├── 3-SelfTrainingLoop.ipynb
│   ├── 4-TrajectoryOptimization.ipynb
│   ├── 5-mRAG-Pipeline.ipynb
│   └── 6-CompleteDemo.ipynb
│
├── app/
│   ├── main.py
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── planner.py              # Learning planner
│   │   ├── searcher.py             # Learning searcher
│   │   ├── reasoner.py             # Learning reasoner
│   │   └── coordinator.py          # Learning coordinator
│   ├── self_training.py            # Self-training loop
│   ├── reward_system.py            # Reward computation
│   ├── trajectory_optimizer.py     # Trajectory sampling
│   ├── memory.py                   # Trajectory memory
│   ├── requirements.txt
│   └── config.yaml
│
└── tests/
    ├── test_reward_system.py
    ├── test_self_training.py
    └── test_agents.py
```

---

## 🚀 Getting Started

### Prerequisites

**Modules to Complete:**
- ✅ Module 7: Reinforcement Learning for RAG
- ✅ Module 4: Agentic RAG & Multi-Agent Systems
- ✅ Module 3: Chain-of-Thought Reasoning
- ✅ Project 2: MA-RAG (this builds on it!)

### Installation

```bash
pip install langchain langgraph langchain-openai
pip install chromadb faiss-cpu
pip install torch transformers  # For reward model
pip install matplotlib seaborn  # For visualization
```

### Quick Start

```python
from app.main import mRAG
from app.self_training import SelfTrainingLoop

# Initialize mRAG
mrag = mRAG(
    vector_db_path="./data/vector_db",
    llm_config={"model": "gpt-4", "temperature": 0}
)

# Create self-training loop
trainer = SelfTrainingLoop(
    agents=mrag.agents,
    reward_model=mrag.reward_model
)

# Process query and learn
result = trainer.process_query(
    "What is the capital of the country that hosted the 2016 Olympics?"
)

print("Answer:", result['answer'])
print("Reward:", result['reward'])

# Train on multiple queries to see improvement
queries = ["...", "...", "..."]  # Your training queries
for i, query in enumerate(queries):
    result = trainer.process_query(query)
    print(f"Query {i+1}: Reward = {result['reward']:.2f}")
```

---

## 📊 Expected Results

After training on 100+ queries, you should see:

1. **Reward Improvement**: +0.15 to +0.25 increase
2. **Speed Improvement**: 20-30% faster execution
3. **Success Rate**: +10-15% on complex queries
4. **Efficiency**: Fewer redundant retrieval steps

---

## 🎓 Learning Objectives

By completing this project, you will:

1. ✅ Implement reinforcement learning for RAG
2. ✅ Design reward systems for multi-agent systems
3. ✅ Build self-improving AI systems
4. ✅ Optimize agent collaboration
5. ✅ Create production-ready learning RAG

---

## 📖 References

- **Paper**: [mRAG: Self-Training for Multi-Agent RAG](https://arxiv.org/abs/2506.10844)
- **Reinforcement Learning**: [Sutton & Barto RL Book](http://incompleteideas.net/book/)
- **Agent Learning**: [Learning to Collaborate](https://arxiv.org/abs/2103.00020)

---

**Ready to build self-improving AI?** 🚀

Start with notebook **1-AgentArchitecture.ipynb**!

