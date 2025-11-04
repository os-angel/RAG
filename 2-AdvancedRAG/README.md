# 📘 Module 2: Advanced RAG Techniques

## 🎯 Module Overview

Welcome to **Advanced RAG**! Now that you understand the basics, this module teaches you how to optimize RAG systems for production use.

### What You'll Learn
- ✅ Advanced chunking strategies for better retrieval
- ✅ Query transformation techniques
- ✅ Re-ranking retrieved documents
- ✅ Hybrid search (vector + keyword)
- ✅ Context compression to save tokens
- ✅ Self-RAG and corrective RAG

### Prerequisites
- ✅ Module 0: Data Ingestion
- ✅ Module 1: Traditional RAG

---

## 📚 Why Advanced Techniques Matter

### Traditional RAG Limitations:

❌ **Poor Retrieval**: Simple semantic search misses relevant documents
❌ **Large Context**: Retrieved chunks waste tokens on irrelevant content
❌ **Single Query**: One search query may not capture all aspects
❌ **No Re-ranking**: Initial retrieval order may not be optimal
❌ **No Verification**: System doesn't check if retrieved docs are useful

### Advanced RAG Solutions:

✅ **Smart Chunking**: Preserve semantic meaning while splitting
✅ **Query Enhancement**: Generate multiple query variations
✅ **Hybrid Search**: Combine semantic + keyword search
✅ **Re-ranking**: Reorder results by relevance
✅ **Context Compression**: Extract only relevant parts
✅ **Self-Reflection**: System evaluates its own retrieval

---

## 🗂️ Module Contents

### 1. Chunking Strategies

**Notebook**: `1-ChunkingStrategies.ipynb`

**What You'll Learn:**
- Fixed-size vs semantic chunking
- Recursive character splitting
- Sentence-based chunking
- Overlap strategies
- Document-aware splitting
- Chunk size optimization

**Key Concepts:**
- Chunk size affects retrieval precision
- Overlap maintains context across chunks
- Different documents need different strategies
- Metadata preservation is critical

---

### 2. Query Transformation

**Notebook**: `2-QueryTransformation.ipynb`

**Techniques Covered:**

#### Multi-Query
Generate multiple search queries from one user question:
```
Question: "What is RAG?"
→ Query 1: "Retrieval Augmented Generation definition"
→ Query 2: "How does RAG work?"
→ Query 3: "RAG architecture components"
```

#### HyDE (Hypothetical Document Embeddings)
Generate a hypothetical answer, embed it, search:
```
Question: "What causes rain?"
→ Generate: "Rain occurs when water vapor condenses..."
→ Embed hypothetical answer → Search
```

#### Step-Back Prompting
Ask a broader question first:
```
Question: "What's the capital of France?"
→ Step back: "What are European capitals?"
→ Then answer specific question
```

---

### 3. Re-Ranking

**Notebook**: `3-Reranking.ipynb`

**Why Re-rank?**
- Initial retrieval may not be optimal
- Semantic search alone misses nuances
- Re-ranking with cross-encoder is more accurate

**Methods:**

#### Cross-Encoder Re-ranking
```python
# Initial retrieval (fast, bi-encoder)
docs = vectorstore.search(query, k=20)

# Re-rank (slower but more accurate, cross-encoder)
reranked = reranker.rerank(query, docs)
top_docs = reranked[:5]  # Keep top 5
```

#### LLM-based Re-ranking
Use LLM to score relevance:
```python
for doc in docs:
    prompt = f"Rate relevance (0-10): Query: {query}, Doc: {doc}"
    score = llm.generate(prompt)
```

---

### 4. Hybrid Search

**Notebook**: `4-HybridSearch.ipynb`

**Concept**: Combine vector (semantic) + keyword (BM25) search

**Why?**
- Vector search: Good for semantic similarity
- Keyword search: Good for exact matches, names, codes
- Hybrid: Best of both worlds

**Implementation:**
```
Query: "Python programming"

Vector Search → ["Python for ML", "Python basics", ...]
BM25 Search   → ["Python 3.9 features", "python def syntax", ...]

Combine & Merge → Final ranked results
```

**Fusion Methods:**
- Reciprocal Rank Fusion (RRF)
- Weighted combination
- Ensemble ranking

---

### 5. Context Compression

**Notebook**: `5-ContextCompression.ipynb`

**Problem**: Retrieved documents contain irrelevant content

**Solution**: Extract only relevant sentences/passages

**Techniques:**

#### Extractive Compression
```python
# Before
doc = "...lots of text...relevant sentence...more text..."

# After compression
compressed = "relevant sentence"
```

#### LLM-based Compression
```python
prompt = f"""
Extract only information relevant to: {query}
From: {document}
"""
compressed = llm.generate(prompt)
```

**Benefits:**
- Fewer tokens → lower cost
- More focused context → better answers
- Faster generation

---

### 6. Self-RAG & Corrective RAG

**Notebook**: `6-SelfRAG.ipynb`

### Self-RAG

**Concept**: System evaluates its own retrieval and generation

**Process:**
1. Retrieve documents
2. Evaluate: Are these relevant? (self-reflection)
3. If no: Retrieve again with modified query
4. Generate answer
5. Evaluate: Is answer grounded? (self-verification)
6. If no: Regenerate or indicate uncertainty

**Implementation:**
```python
def self_rag(query):
    # Retrieve
    docs = retrieve(query)

    # Self-reflect on retrieval
    if not is_relevant(docs, query):
        query_transformed = transform_query(query)
        docs = retrieve(query_transformed)

    # Generate
    answer = generate(query, docs)

    # Self-verify
    if not is_grounded(answer, docs):
        answer = regenerate_with_citations(query, docs)

    return answer
```

### Corrective RAG (CRAG)

**Concept**: Detect poor retrieval and correct it

**Steps:**
1. Initial retrieval
2. Relevance check (classifier or LLM)
3. If irrelevant: Search web or use fallback knowledge
4. If partially relevant: Strip irrelevant parts
5. Generate with corrected context

---

## 🏗️ Production Patterns

### Pattern 1: Progressive Retrieval
```
Try simple query → If insufficient → Transform query → Retry
```

### Pattern 2: Ensemble Retrieval
```
Vector Search + BM25 + Dense Passage Retrieval → Fuse results
```

### Pattern 3: Iterative Refinement
```
Retrieve → Generate → Evaluate → If poor → Retrieve more → Regenerate
```

### Pattern 4: Hierarchical RAG
```
Level 1: Retrieve documents
Level 2: Retrieve chunks within documents
Level 3: Extract sentences from chunks
```

---

## 📊 Evaluation Metrics

### Retrieval Metrics:
- **Precision@K**: % of retrieved docs that are relevant
- **Recall@K**: % of relevant docs that are retrieved
- **MRR (Mean Reciprocal Rank)**: Position of first relevant result
- **NDCG**: Normalized Discounted Cumulative Gain

### Generation Metrics:
- **Faithfulness**: Is answer grounded in retrieved docs?
- **Answer Relevance**: Does answer address the question?
- **Context Relevance**: Are retrieved docs relevant to question?

### End-to-End:
- **Accuracy**: Is the final answer correct?
- **Latency**: How fast is the system?
- **Cost**: Token usage and API costs

---

## 🛠️ Tools & Libraries

```bash
# Core
pip install langchain langchain-community

# Retrieval
pip install rank-bm25  # Keyword search
pip install sentence-transformers  # Embeddings

# Re-ranking
pip install cross-encoder  # Re-ranking models

# Compression
pip install transformers  # For compression models
```

---

## 🎓 Learning Path

1. **Read this README** thoroughly
2. **Complete notebooks 1-3** (chunking, query transform, re-ranking)
3. **Experiment** with your own documents
4. **Complete notebooks 4-6** (hybrid search, compression, self-RAG)
5. **Build** a production RAG system
6. **Evaluate** using metrics

---

## 📖 Key Papers

- **RAG**: "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks" (Lewis et al., 2020)
- **HyDE**: "Precise Zero-Shot Dense Retrieval" (Gao et al., 2022)
- **Self-RAG**: "Self-Reflective RAG" (Asai et al., 2023)
- **CRAG**: "Corrective Retrieval Augmented Generation" (Yan et al., 2024)

---

## ❓ Common Questions

**Q: When should I use hybrid search vs pure vector search?**
A: Hybrid when you need exact matches (names, codes, IDs). Pure vector for semantic understanding.

**Q: How much does re-ranking slow down the system?**
A: 50-200ms typically. Worth it for quality-critical applications.

**Q: Should I always compress context?**
A: Yes if using expensive LLMs (GPT-4). Maybe not for cheaper models.

**Q: Is Self-RAG worth the extra LLM calls?**
A: Yes for high-stakes applications (medical, legal). Overkill for casual chatbots.

---

## 🚀 Next Steps

After completing this module:

👉 **Module 3: Chain-of-Thought** - For multi-step reasoning
👉 **Module 4: Agentic RAG** - For autonomous systems

---

**Ready to level up your RAG?** Open `1-ChunkingStrategies.ipynb` and let's optimize! 🔥
