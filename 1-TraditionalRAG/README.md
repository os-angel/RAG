# 📘 Module 1: Traditional RAG (Retrieval-Augmented Generation)

## 🎯 Module Overview

Welcome to the **Traditional RAG** module! This is your foundation for understanding how Retrieval-Augmented Generation works. By the end of this module, you'll understand how to build a complete RAG system from scratch.

### What You'll Learn
- ✅ How embeddings convert text into vectors
- ✅ Vector databases and similarity search
- ✅ Building your first RAG pipeline
- ✅ Different retrieval strategies
- ✅ Integrating LLMs with retrieved context

### Prerequisites
- ✅ Completed Module 0 (Data Ingestion & Parsing)
- Basic Python knowledge
- Understanding of basic machine learning concepts (helpful but not required)

---

## 📚 Theoretical Foundations

### What is RAG?

**Retrieval-Augmented Generation (RAG)** is a technique that enhances Large Language Models (LLMs) by providing them with relevant external knowledge retrieved from a database or document collection.

#### The Problem RAG Solves

LLMs have limitations:
1. **Knowledge Cutoff**: They only know information up to their training date
2. **Hallucinations**: They might generate incorrect information confidently
3. **No Domain-Specific Knowledge**: They lack access to your private/proprietary data
4. **Static Knowledge**: They can't access real-time or updated information

#### How RAG Works

RAG follows a simple but powerful workflow:

```
User Query → Retrieve Relevant Documents → Augment Prompt with Context → Generate Answer
```

**Step-by-Step Process:**

1. **Indexing Phase** (Done Once):
   - Load your documents
   - Split them into chunks
   - Convert chunks to embeddings (vectors)
   - Store embeddings in a vector database

2. **Retrieval Phase** (At Query Time):
   - Convert user query to embedding
   - Find most similar document chunks using vector similarity
   - Retrieve top-k most relevant chunks

3. **Generation Phase**:
   - Combine retrieved chunks with user query
   - Send augmented prompt to LLM
   - LLM generates answer grounded in retrieved context

---

## 🧮 Understanding Embeddings

### What are Embeddings?

**Embeddings** are numerical representations (vectors) of text that capture semantic meaning. Similar concepts have similar vectors.

#### Key Concepts:

**1. Vector Space**
- Text is converted to high-dimensional vectors (e.g., 768, 1536 dimensions)
- Similar meanings = similar vectors = close in vector space
- Example: "cat" and "kitten" will be closer than "cat" and "car"

**2. Semantic Similarity**
- Embeddings capture meaning, not just keywords
- "I love pizza" ≈ "Pizza is my favorite food" (similar embeddings)
- Traditional keyword search would miss this!

**3. Embedding Models**
Popular models you'll use:
- **OpenAI text-embedding-ada-002**: 1536 dimensions, excellent quality
- **Sentence Transformers**: Open-source, various sizes
- **Cohere Embed**: Multilingual support
- **HuggingFace Models**: Many specialized options

#### Why Embeddings Matter for RAG

- Enable **semantic search** (meaning-based, not keyword-based)
- Allow **efficient similarity computation** (vector math)
- Support **scalable retrieval** (billions of documents)

---

## 🗄️ Vector Databases

### What is a Vector Database?

A **vector database** is a specialized database optimized for storing and querying high-dimensional vectors (embeddings).

#### Traditional Database vs Vector Database

| Feature | Traditional DB | Vector DB |
|---------|---------------|-----------|
| Data Type | Structured (rows/columns) | Vectors (embeddings) |
| Query Type | Exact match (WHERE id=5) | Similarity search |
| Search Method | Indexes (B-trees) | Nearest neighbor search |
| Use Case | Transactions, CRUD | Semantic search, ML |

#### How Vector Databases Work

**1. Indexing Algorithms**
- **HNSW (Hierarchical Navigable Small World)**: Fast, accurate, most popular
- **IVF (Inverted File Index)**: Good for large datasets
- **LSH (Locality-Sensitive Hashing)**: Fast but less accurate

**2. Similarity Metrics**
- **Cosine Similarity**: Measures angle between vectors (most common)
- **Euclidean Distance**: Straight-line distance
- **Dot Product**: Similar to cosine but considers magnitude

**3. Popular Vector Databases**
- **FAISS** (by Meta): In-memory, extremely fast, great for prototyping
- **Chroma**: Simple, Python-native, good for development
- **Pinecone**: Managed, scalable, cloud-native
- **Weaviate**: Open-source, feature-rich
- **Qdrant**: Modern, Rust-based, high performance

#### Choosing the Right Vector Database

| Database | Best For | Pros | Cons |
|----------|----------|------|------|
| **FAISS** | Prototyping, local dev | Free, fast, simple | Not distributed, in-memory only |
| **Chroma** | Development, small projects | Easy setup, good docs | Limited scale |
| **Pinecone** | Production, large scale | Managed, scalable, reliable | Costs money |
| **Weaviate** | Self-hosted production | Feature-rich, open-source | Complex setup |

---

## 🔍 Retrieval Strategies

### Basic Retrieval Methods

**1. Top-K Retrieval**
- Retrieve k most similar documents
- Simple and effective
- Default for most RAG systems

**2. Similarity Threshold**
- Only retrieve documents above similarity score
- Filters out irrelevant results
- Useful when query might not match any documents

**3. MMR (Maximal Marginal Relevance)**
- Balances relevance and diversity
- Avoids redundant results
- Better for exploratory queries

### Advanced Retrieval (Covered in Module 2)
- Hybrid search (vector + keyword)
- Re-ranking
- Multi-query retrieval
- Hypothetical document embeddings (HyDE)

---

## 🤖 Generation with Context

### Prompt Engineering for RAG

The way you structure your prompt significantly impacts answer quality.

**Basic RAG Prompt Template:**
```
Context: {retrieved_documents}

Question: {user_query}

Instructions: Answer the question based only on the provided context.
If the context doesn't contain the answer, say "I don't have enough information."

Answer:
```

**Key Principles:**
1. **Clear Instructions**: Tell the LLM to use only provided context
2. **Context First**: Put context before the question
3. **Explicit Constraints**: Specify what to do when information is missing
4. **Formatting**: Structure makes it easier for LLM to parse

### Handling Retrieved Context

**Challenges:**
- **Token Limits**: LLMs have maximum context lengths
- **Noise**: Not all retrieved chunks may be relevant
- **Order Matters**: LLMs perform better with important info at start/end

**Solutions:**
- **Context Compression**: Remove irrelevant parts
- **Re-ranking**: Order chunks by relevance
- **Chunking Strategy**: Smaller chunks = more precise retrieval
- **Metadata Filtering**: Pre-filter by source, date, etc.

---

## 🏗️ Building a Complete RAG Pipeline

### Architecture Components

```
┌─────────────────────────────────────────────────────────┐
│                   RAG PIPELINE                          │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  1. INDEXING (Offline)                                 │
│     ┌──────────┐    ┌──────────┐    ┌──────────┐     │
│     │Documents │ → │ Chunking  │ → │Embeddings │      │
│     └──────────┘    └──────────┘    └──────────┘      │
│                                            ↓            │
│                                     ┌─────────────┐    │
│                                     │Vector Store │    │
│                                     └─────────────┘    │
│                                                         │
│  2. RETRIEVAL (At Query Time)                          │
│     ┌──────────┐    ┌───────────┐   ┌──────────┐     │
│     │  Query   │ → │  Embed    │ → │ Search   │      │
│     └──────────┘    └───────────┘   └──────────┘      │
│                                            ↓            │
│                                     ┌─────────────┐    │
│                                     │  Top-K      │    │
│                                     │  Chunks     │    │
│                                     └─────────────┘    │
│                                                         │
│  3. GENERATION                                         │
│     ┌──────────┐    ┌───────────┐   ┌──────────┐     │
│     │Context + │ → │    LLM     │ → │  Answer  │     │
│     │  Query   │    │            │   │          │     │
│     └──────────┘    └───────────┘   └──────────┘     │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

### Implementation Steps (Covered in Notebooks)

Each notebook in this module covers one component:

1. **Notebook 1: Embeddings Basics** - Understanding and creating embeddings
2. **Notebook 2: Vector Databases** - Setting up and using FAISS, Chroma, Pinecone
3. **Notebook 3: Simple RAG Pipeline** - Building your first end-to-end RAG
4. **Notebook 4: Retrieval Strategies** - Different ways to retrieve documents
5. **Notebook 5: Generation with Context** - Integrating LLMs effectively

---

## 📊 Evaluation Metrics

### How to Measure RAG Performance

**Retrieval Metrics:**
- **Precision@K**: How many retrieved docs are relevant?
- **Recall@K**: Did we retrieve all relevant docs?
- **MRR (Mean Reciprocal Rank)**: Position of first relevant result

**Generation Metrics:**
- **Faithfulness**: Is answer grounded in retrieved context?
- **Answer Relevance**: Does answer address the question?
- **Context Relevance**: Are retrieved chunks relevant?

**End-to-End Metrics:**
- **Accuracy**: Is the final answer correct?
- **Latency**: How fast is the system?
- **Cost**: Token usage and API costs

---

## 🎓 Learning Path

### Recommended Order

1. **Start Here**: Read this entire README
2. **Hands-On**: Work through notebooks 1-5 in order
3. **Experiment**: Try different embedding models and databases
4. **Build**: Create a RAG system for your own documents
5. **Next**: Move to Module 2 (Advanced RAG) for optimization

### Common Pitfalls to Avoid

❌ **Chunk size too large** → Retrieved context not specific enough
❌ **Chunk size too small** → Missing important context
❌ **No chunk overlap** → Context split across chunks
❌ **Wrong similarity metric** → Poor retrieval quality
❌ **Not testing retrieval** → Assuming retrieved docs are good
❌ **Ignoring metadata** → Missing filtering opportunities

---

## 🛠️ Tools & Libraries

### Required Installations

```bash
# Core libraries
pip install langchain langchain-community langchain-openai

# Vector databases
pip install faiss-cpu chromadb pinecone-client

# Embedding models
pip install sentence-transformers openai

# Utilities
pip install python-dotenv tiktoken
```

### Environment Setup

You'll need API keys for:
- **OpenAI** (for embeddings and LLM)
- **Pinecone** (optional, for cloud vector database)
- **Cohere** (optional, alternative embeddings)

Create a `.env` file:
```
OPENAI_API_KEY=your_key_here
PINECONE_API_KEY=your_key_here
COHERE_API_KEY=your_key_here
```

---

## 🎯 Module Objectives

By completing this module, you will be able to:

✅ Explain how RAG works at a conceptual level
✅ Create embeddings from text using various models
✅ Set up and use vector databases (FAISS, Chroma, Pinecone)
✅ Build a complete RAG pipeline from scratch
✅ Implement different retrieval strategies
✅ Integrate LLMs with retrieved context effectively
✅ Evaluate RAG system performance

---

## 📖 Additional Resources

### Papers
- **Original RAG Paper**: "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks" (Lewis et al., 2020)
- **Dense Passage Retrieval**: "Dense Passage Retrieval for Open-Domain Question Answering" (Karpukhin et al., 2020)

### Documentation
- [LangChain RAG Guide](https://python.langchain.com/docs/use_cases/question_answering/)
- [FAISS Documentation](https://faiss.ai/)
- [Sentence Transformers](https://www.sbert.net/)

### Blog Posts
- [Pinecone: What is RAG?](https://www.pinecone.io/learn/retrieval-augmented-generation/)
- [LlamaIndex RAG Guide](https://docs.llamaindex.ai/en/stable/getting_started/concepts.html)

---

## ❓ FAQ

**Q: What's the difference between RAG and fine-tuning?**
A: Fine-tuning updates model weights with new data (expensive, static). RAG retrieves external knowledge at query time (flexible, dynamic, cheaper).

**Q: How many chunks should I retrieve (k)?**
A: Start with 3-5. More isn't always better due to token limits and noise. Experiment!

**Q: Can I use RAG without OpenAI?**
A: Yes! Use open-source embedding models (Sentence Transformers) and open LLMs (Llama, Mistral).

**Q: How do I handle very large document collections?**
A: Use a scalable vector database (Pinecone, Weaviate), implement metadata filtering, and consider hierarchical retrieval.

**Q: My RAG system gives wrong answers. What should I check?**
A: Test retrieval quality first! Often the issue is poor retrieval, not generation. Check if relevant chunks are being retrieved.

---

## 🚀 Ready to Start?

Open **1-EmbeddingsBasics.ipynb** and let's begin your RAG journey!

---

**Next Module**: [2-AdvancedRAG](../2-AdvancedRAG/README.md) - Learn advanced techniques to optimize your RAG system
