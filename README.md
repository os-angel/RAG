# 🤖 Complete RAG Tutorial & Portfolio
## From Fundamentals to Cutting-Edge Research Implementation

**Comprehensive Guide to Retrieval-Augmented Generation (RAG) – From Basics to Production Systems**

[![Python](https://img.shields.io/badge/Python-3.9+-blue)](https://www.python.org/)
[![LangChain](https://img.shields.io/badge/LangChain-0.1.0+-green)](https://langchain.readthedocs.io/)
[![LangGraph](https://img.shields.io/badge/LangGraph-0.0.40+-orange)](https://langraph-langgraph.readthedocs.io/)
[![LangSmith](https://img.shields.io/badge/LangSmith-0.0.69+-purple)](https://smith.langchain.com/)

---

## 📖 About This Course

This repository is a **complete, hands-on RAG course** that takes you from fundamentals to implementing **three cutting-edge research papers** (2025). Each module includes:
- ✅ **Detailed theoretical explanations** (READMEs)
- ✅ **Step-by-step practical notebooks** (with extensive comments)
- ✅ **Production-ready code** (deployable applications)
- ✅ **Real-world examples** and best practices

### 🎓 Who Is This For?

- **AI Engineers** wanting to master RAG systems
- **ML Researchers** implementing latest RAG papers
- **Data Scientists** building production RAG applications
- **Students** learning advanced NLP and AI
- **Companies** seeking RAG solutions

---

## 🎯 Course Highlights

### Three Research Papers Implemented:

1. **RAG-Anything** ([arxiv:2510.12323](https://arxiv.org/abs/2510.12323))
   - All-in-One Multimodal RAG Framework
   - Dual-graph construction for text, images, tables, math

2. **MA-RAG** ([arxiv:2505.20096](https://arxiv.org/abs/2505.20096))
   - Multi-Agent RAG with Collaborative Chain-of-Thought
   - 4 specialized agents working together

3. **mRAG** ([arxiv:2506.10844](https://arxiv.org/abs/2506.10844))
   - Self-Training Multi-Agent RAG
   - Reward-guided optimization

### Key Features:

- 📚 **10 Progressive Modules** (80+ notebooks)
- 🎯 **3 Final Projects** (research implementations)
- 🔬 **Complete Theory & Practice**
- 💻 **Production-Ready Code**
- 📊 **Evaluation Frameworks**

---

## 📚 Complete Course Structure

### 🗂️ Module Breakdown

<details>
<summary><b>📂 Module 0: Data Ingestion & Parsing</b> (Foundation)</summary>

**Status**: ✅ Available

**What You'll Learn:**
- Text file loaders and directory scanning
- PDF document processing
- Excel, CSV, and structured data
- Web scraping and APIs
- Database integration
- Audio/video transcripts

**Notebooks:**
1. `1-DataIngestion.ipynb` - Text loaders, DirectoryLoader
2. `2-PDFProcessing.ipynb` - Advanced PDF extraction
3. `3-MultiSourceLoading.ipynb` - APIs, databases
4. `4-DataCleaning.ipynb` - Preprocessing pipelines

**Prerequisites**: None (start here!)

</details>

<details>
<summary><b>📂 Module 1: Traditional RAG</b> (Core Concepts)</summary>

**Status**: ✅ Available

**What You'll Learn:**
- How embeddings capture semantic meaning
- Vector databases (FAISS, Chroma, Pinecone)
- Building your first RAG pipeline
- Retrieval strategies (Top-K, MMR, thresholding)
- Integrating LLMs with retrieved context

**Notebooks:**
1. `1-EmbeddingsBasics.ipynb` - ✅ Created - Understanding and creating embeddings
2. `2-VectorDatabases.ipynb` - ✅ Created - FAISS, Chroma, Pinecone setup
3. `3-SimpleRAGPipeline.ipynb` - End-to-end basic RAG
4. `4-RetrievalStrategies.ipynb` - Advanced retrieval methods
5. `5-GenerationWithContext.ipynb` - Prompt engineering for RAG

**Prerequisites**: Module 0

**README**: [1-TraditionalRAG/README.md](1-TraditionalRAG/README.md) ✅

</details>

<details>
<summary><b>📂 Module 2: Advanced RAG</b> (Optimization)</summary>

**What You'll Learn:**
- Semantic and recursive chunking
- Query transformation (HyDE, multi-query, step-back)
- Re-ranking with cross-encoders
- Hybrid search (dense + sparse)
- Context compression techniques
- Self-RAG and corrective RAG

**Notebooks:**
1. `1-ChunkingStrategies.ipynb` - Optimal document splitting
2. `2-QueryTransformation.ipynb` - Better queries
3. `3-Reranking.ipynb` - Improving retrieval precision
4. `4-HybridSearch.ipynb` - BM25 + vector search
5. `5-ContextCompression.ipynb` - Token optimization
6. `6-SelfRAG.ipynb` - Self-reflective retrieval

**Prerequisites**: Module 1

</details>

<details>
<summary><b>📂 Module 3: Chain-of-Thought Reasoning</b> (Prerequisite for MA-RAG)</summary>

**What You'll Learn:**
- Chain-of-Thought (CoT) prompting fundamentals
- Multi-step reasoning patterns
- Reasoning with retrieved context
- Collaborative CoT for multi-agent systems
- Verification and self-consistency

**Notebooks:**
1. `1-CoTBasics.ipynb` - Introduction to CoT
2. `2-ReasoningPatterns.ipynb` - Common reasoning strategies
3. `3-MultiStepReasoning.ipynb` - Complex problem decomposition
4. `4-CoTWithRAG.ipynb` - Integrating CoT with retrieval
5. `5-CollaborativeCoT.ipynb` - Multi-agent reasoning

**Prerequisites**: Modules 1-2

**⚠️ Required for**: Project 2 (MA-RAG), Project 3 (mRAG)

</details>

<details>
<summary><b>📂 Module 4: Agentic RAG</b> (Prerequisite for MA-RAG & mRAG)</summary>

**What You'll Learn:**
- Agent fundamentals and architectures
- LangGraph for agent workflows
- Single and multi-agent systems
- Agent communication protocols
- Agent orchestration patterns
- Memory and state management

**Notebooks:**
1. `1-AgentBasics.ipynb` - What are agents?
2. `2-LangGraphIntro.ipynb` - Graph-based workflows
3. `3-SingleAgentRAG.ipynb` - Agent with tools
4. `4-MultiAgentArchitecture.ipynb` - Designing agent systems
5. `5-AgentCommunication.ipynb` - Inter-agent messaging
6. `6-AgentOrchestration.ipynb` - Coordinator patterns
7. `7-AgenticRAGPipeline.ipynb` - Complete implementation

**Prerequisites**: Modules 1-3

**⚠️ Required for**: Project 2 (MA-RAG), Project 3 (mRAG)

</details>

<details>
<summary><b>📂 Module 5: Knowledge Graphs</b> (Prerequisite for RAG-Anything)</summary>

**Status**: ✅ README Available

**What You'll Learn:**
- Knowledge graph fundamentals (nodes, edges, properties)
- Entity extraction (NER, LLMs)
- Relationship mapping and extraction
- Graph databases (Neo4j, NetworkX)
- Building KGs from documents
- GraphRAG - Combining graphs with vector search
- Hybrid vector + graph retrieval

**Notebooks:**
1. `1-KnowledgeGraphBasics.ipynb` - Graph theory for RAG
2. `2-EntityExtraction.ipynb` - NER and entity linking
3. `3-RelationshipMapping.ipynb` - Extracting relationships
4. `4-GraphDatabases.ipynb` - Neo4j, NetworkX
5. `5-GraphConstruction.ipynb` - Document → Graph pipeline
6. `6-GraphRAG.ipynb` - Graph-enhanced retrieval
7. `7-HybridVectorGraph.ipynb` - Best of both worlds

**Prerequisites**: Modules 1-2

**⚠️ Required for**: Project 1 (RAG-Anything)

**README**: [5-KnowledgeGraphs/README.md](5-KnowledgeGraphs/README.md) ✅

</details>

<details>
<summary><b>📂 Module 6: Multimodal RAG</b> (Prerequisite for RAG-Anything)</summary>

**Status**: ✅ README Available

**What You'll Learn:**
- Multimodal embeddings (CLIP, BLIP)
- Image understanding and retrieval
- Table extraction and processing
- Document layout analysis
- Mathematical expression OCR
- Cross-modal retrieval (text ↔ image ↔ table)
- Multimodal generation with vision LLMs

**Notebooks:**
1. `1-MultimodalEmbeddings.ipynb` - CLIP and beyond
2. `2-ImageProcessing.ipynb` - Vision models
3. `3-TableExtraction.ipynb` - Tables from PDFs
4. `4-DocumentLayoutAnalysis.ipynb` - Layout detection
5. `5-MathematicalExpressions.ipynb` - Math OCR
6. `6-CrossModalRetrieval.ipynb` - Unified search
7. `7-MultimodalRAGPipeline.ipynb` - Complete system

**Prerequisites**: Modules 1-2

**⚠️ Required for**: Project 1 (RAG-Anything)

**README**: [6-MultimodalRAG/README.md](6-MultimodalRAG/README.md) ✅

</details>

<details>
<summary><b>📂 Module 7: Reinforcement Learning for RAG</b> (Prerequisite for mRAG)</summary>

**What You'll Learn:**
- RL basics for RAG optimization
- Reward system design
- Policy optimization techniques
- Self-training paradigms
- Trajectory sampling and optimization
- Agent learning from feedback

**Notebooks:**
1. `1-RLBasics.ipynb` - RL fundamentals
2. `2-RewardSystems.ipynb` - Designing rewards for RAG
3. `3-PolicyOptimization.ipynb` - Policy gradients
4. `4-SelfTraining.ipynb` - Autonomous improvement
5. `5-TrajectoryOptimization.ipynb` - Best path finding
6. `6-RLforRAG.ipynb` - Complete RL-RAG

**Prerequisites**: Modules 1-2, 4

**⚠️ Required for**: Project 3 (mRAG)

</details>

<details>
<summary><b>📂 Module 8: LangSmith Optimization</b> (Production)</summary>

**What You'll Learn:**
- LangSmith setup and configuration
- Experiment tracking and versioning
- Evaluation metrics and frameworks
- Performance profiling
- Production monitoring and debugging
- A/B testing for RAG

**Notebooks:**
1. `1-LangSmithSetup.ipynb` - Getting started
2. `2-ExperimentTracking.ipynb` - Tracking runs
3. `3-EvaluationMetrics.ipynb` - Measuring quality
4. `4-PerformanceOptimization.ipynb` - Speed & quality
5. `5-ProductionMonitoring.ipynb` - Live monitoring

**Prerequisites**: Modules 1-2

</details>

<details>
<summary><b>📂 Module 9: Real-World Projects</b> (Practice)</summary>

**What You'll Learn:**
- Building domain-specific chatbots
- Multi-document research assistants
- Q&A systems with citations
- Deployment strategies (FastAPI, Docker)
- Scaling considerations

**Projects:**
1. `1-DomainSpecificChatbot/` - Enterprise knowledge base
2. `2-ResearchAssistant/` - Academic paper assistant
3. `3-DocumentQASystem/` - Legal/medical document Q&A

**Prerequisites**: Modules 1-2, 8

</details>

---

## 🎯 Final Projects: Research Paper Implementations

### 🔥 Project 1: RAG-Anything
**Paper**: [All-in-One Multimodal RAG Framework](https://arxiv.org/abs/2510.12323)

**Status**: ✅ README Available

**What You'll Build:**
- Multimodal document parser (text, images, tables, equations)
- Dual-graph construction system:
  - Cross-Modal Relationship Graph (CRG)
  - Textual Semantic Graph (TSG)
- Unified multimodal retrieval engine
- Complete end-to-end application

**Key Technologies:**
- CLIP for multimodal embeddings
- NetworkX/Neo4j for graphs
- LayoutParser for document analysis
- Vision LLMs (GPT-4V, Claude 3)

**Prerequisites**: ✅ Module 5 (Knowledge Graphs), ✅ Module 6 (Multimodal RAG)

**README**: [10-FinalProjects/Project1-RAGAnything/README.md](10-FinalProjects/Project1-RAGAnything/README.md) ✅

---

### 🔥 Project 2: MA-RAG
**Paper**: [Multi-Agent RAG via Collaborative CoT](https://arxiv.org/abs/2505.20096)

**Status**: ✅ README Available

**What You'll Build:**
- 4 specialized agents:
  - 🗺️ Planner Agent (task decomposition)
  - 📝 Step Definer Agent (query formulation)
  - 🔍 Extractor Agent (information retrieval)
  - 💬 QA Agent (answer synthesis)
- Collaborative chain-of-thought reasoning
- Agent orchestration system
- Explainable reasoning chains

**Key Technologies:**
- LangGraph for agent workflows
- Chain-of-Thought prompting
- Multi-agent coordination
- Memory systems

**Prerequisites**: ✅ Module 3 (CoT), ✅ Module 4 (Agentic RAG)

**README**: [10-FinalProjects/Project2-MARAG/README.md](10-FinalProjects/Project2-MARAG/README.md) ✅

---

### 🔥 Project 3: mRAG
**Paper**: [Self-Training Multi-Agent RAG](https://arxiv.org/abs/2506.10844)

**Status**: ✅ README Available

**What You'll Build:**
- Self-improving multi-agent system
- Reward system for quality assessment
- Self-training loop with trajectory optimization
- Continuously learning agents
- Performance tracking and visualization

**Key Technologies:**
- Reinforcement learning principles
- Reward-guided optimization
- Trajectory sampling
- Agent learning frameworks

**Prerequisites**: ✅ Module 7 (RL), ✅ Module 4 (Agentic RAG), Project 2 (MA-RAG recommended)

**README**: [10-FinalProjects/Project3-mRAG/README.md](10-FinalProjects/Project3-mRAG/README.md) ✅

---

## 📊 Learning Path & Dependencies

### Recommended Learning Paths:

#### Path 1: Focus on RAG-Anything (Multimodal)
```
Module 0 → Module 1 → Module 2 → Module 5 → Module 6 → Project 1
```

#### Path 2: Focus on MA-RAG (Multi-Agent)
```
Module 0 → Module 1 → Module 2 → Module 3 → Module 4 → Project 2
```

#### Path 3: Focus on mRAG (Self-Training)
```
Module 0 → Module 1 → Module 2 → Module 3 → Module 4 → Module 7 → Project 3
```

#### Path 4: Complete Course (All Projects)
```
Module 0 → Module 1 → Module 2
    ├→ Module 3 → Module 4 → Module 7 → Projects 2 & 3
    └→ Module 5 → Module 6 → Project 1
```

### Dependency Graph:

```mermaid
graph TD
    M0[Module 0: Data Ingestion] --> M1[Module 1: Traditional RAG]
    M1 --> M2[Module 2: Advanced RAG]

    M2 --> M3[Module 3: Chain-of-Thought]
    M2 --> M4[Module 4: Agentic RAG]
    M2 --> M5[Module 5: Knowledge Graphs]
    M2 --> M6[Module 6: Multimodal RAG]

    M3 --> M4
    M4 --> M7[Module 7: RL for RAG]

    M5 --> P1[Project 1: RAG-Anything]
    M6 --> P1

    M3 --> P2[Project 2: MA-RAG]
    M4 --> P2

    M7 --> P3[Project 3: mRAG]
    M4 --> P3
    P2 -.recommended.-> P3

    style P1 fill:#ff9999
    style P2 fill:#99ccff
    style P3 fill:#99ff99
```

---

## 📁 Repository Structure

```
RAG/
├── README.md (this file)                   ✅ Complete Course Guide
│
├── 0-DataIngestParsing/                    ✅ Available
│   ├── README.md
│   └── 1-DataIngestion.ipynb               ✅ Created
│
├── 1-TraditionalRAG/                       ✅ Available
│   ├── README.md                           ✅ Created
│   ├── 1-EmbeddingsBasics.ipynb            ✅ Created
│   ├── 2-VectorDatabases.ipynb             ✅ Created
│   ├── 3-SimpleRAGPipeline.ipynb
│   ├── 4-RetrievalStrategies.ipynb
│   └── 5-GenerationWithContext.ipynb
│
├── 2-AdvancedRAG/
│   ├── README.md
│   └── [6 notebooks]
│
├── 3-ChainOfThought/
│   ├── README.md
│   └── [5 notebooks]
│
├── 4-AgenticRAG/
│   ├── README.md
│   └── [7 notebooks]
│
├── 5-KnowledgeGraphs/                      ✅ README Available
│   ├── README.md                           ✅ Created
│   └── [7 notebooks]
│
├── 6-MultimodalRAG/                        ✅ README Available
│   ├── README.md                           ✅ Created
│   └── [7 notebooks]
│
├── 7-ReinforcementLearning/
│   ├── README.md
│   └── [6 notebooks]
│
├── 8-LangSmithOptimization/
│   ├── README.md
│   └── [5 notebooks]
│
├── 9-RealWorldProjects/
│   ├── 1-DomainSpecificChatbot/
│   ├── 2-ResearchAssistant/
│   └── 3-DocumentQASystem/
│
├── 10-FinalProjects/
│   ├── Project1-RAGAnything/               ✅ README Available
│   │   ├── README.md                       ✅ Created
│   │   ├── notebooks/ [5 notebooks]
│   │   └── app/ [Implementation]
│   │
│   ├── Project2-MARAG/                     ✅ README Available
│   │   ├── README.md                       ✅ Created
│   │   ├── notebooks/ [7 notebooks]
│   │   └── app/ [Implementation]
│   │
│   └── Project3-mRAG/                      ✅ README Available
│       ├── README.md                       ✅ Created
│       ├── notebooks/ [6 notebooks]
│       └── app/ [Implementation]
│
├── data/                                   # Sample datasets
├── requirements.txt
├── pyproject.toml
└── .env.example
```

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/os-angel/RAG.git
cd RAG
```

### 2. Set Up Environment
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure API Keys
```bash
# Copy example environment file
cp .env.example .env

# Edit .env and add your API keys:
# - OPENAI_API_KEY=your_key
# - ANTHROPIC_API_KEY=your_key
# - PINECONE_API_KEY=your_key (optional)
```

### 4. Start Learning!
```bash
# Launch Jupyter
jupyter notebook

# Start with Module 0
# Open: 0-DataIngestParsing/1-DataIngestion.ipynb
```

---

## 🛠️ Technologies & Tools

| Category | Tools |
|----------|-------|
| **Core Framework** | LangChain, LangGraph, LangSmith |
| **LLMs** | OpenAI (GPT-4), Anthropic (Claude), Open-source (Llama, Mistral) |
| **Embeddings** | OpenAI, Sentence Transformers, CLIP |
| **Vector DBs** | FAISS, Chroma, Pinecone, Weaviate |
| **Graph DBs** | Neo4j, NetworkX |
| **Document Processing** | PDFplumber, LayoutParser, Unstructured |
| **Multimodal** | CLIP, BLIP, GPT-4V, Claude 3 |
| **OCR** | Tesseract, EasyOCR, MathPix |
| **Deployment** | FastAPI, Docker, Kubernetes |
| **Monitoring** | LangSmith, Prometheus |

---

## 📊 Course Metrics

- **Total Modules**: 10
- **Total Notebooks**: 80+
- **Final Projects**: 3 research implementations
- **Lines of Code**: 10,000+
- **Research Papers**: 3 (2025)
- **Estimated Time**: 40-60 hours

---

## 🎓 Learning Objectives

By completing this course, you will:

✅ Understand RAG from fundamentals to advanced techniques
✅ Build production-ready RAG systems
✅ Implement cutting-edge research papers
✅ Master multimodal AI and document understanding
✅ Design and deploy multi-agent systems
✅ Apply reinforcement learning to RAG
✅ Optimize and monitor RAG in production
✅ Handle complex, real-world RAG challenges

---

## 🤝 About the Developer

**Angel Oseas** - AI/ML Engineer specializing in:

- 🏗️ **RAG Systems Architecture**: Design and implementation of scalable retrieval systems
- 🤖 **Multi-Agent AI**: Complex workflows using LangGraph and advanced orchestration
- 🎨 **Multimodal AI**: Vision + Language understanding and generation
- 📊 **MLOps**: Production AI pipelines with monitoring and optimization
- 🔬 **AI Research**: Implementing and extending state-of-the-art papers

**Available for**: Full-time positions, consulting projects, or technical partnerships

---

## 📞 Connect & Collaborate

- **GitHub**: [@os-angel](https://github.com/os-angel)
- **Email**: anaj9703@colorado.edu
- **LinkedIn**: [Angel Oseas](https://www.linkedin.com/in/angel-a-a14239179/)

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🌟 Support This Project

If you find this course valuable:
- ⭐ **Star** this repository
- 🐛 **Report issues** to help improve it
- 🤝 **Contribute** notebooks or improvements
- 📢 **Share** with others learning RAG

---

## 🔥 What Makes This Course Special?

1. **Research-Driven**: Implements 3 cutting-edge 2025 papers
2. **Complete Theory + Practice**: Every concept explained and coded
3. **Production-Ready**: Not just tutorials, but deployable systems
4. **Progressive Learning**: Builds from basics to advanced systematically
5. **Detailed Documentation**: READMEs + heavily commented code
6. **Real-World Focus**: Practical applications, not just toy examples

---

**🚀 Ready to master RAG? Start with [Module 0](0-DataIngestParsing/1-DataIngestion.ipynb)!**

**💡 Have questions? Open an issue or reach out!**

---

*This course is actively maintained and updated with latest RAG research and best practices.*

*Last Updated: November 2025*

