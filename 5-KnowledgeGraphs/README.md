# 🕸️ Module 5: Knowledge Graphs & Graph-RAG

## 🎯 Module Overview

Welcome to the **Knowledge Graphs** module! This module is **CRITICAL** for understanding **RAG-Anything** (Project 1), which uses dual-graph construction for multimodal retrieval.

### What You'll Learn
- ✅ What knowledge graphs are and why they're powerful
- ✅ How to extract entities and relationships from text
- ✅ Building knowledge graphs from documents
- ✅ Graph databases (Neo4j, NetworkX)
- ✅ Graph-enhanced RAG (GraphRAG)
- ✅ Combining vector search with graph traversal

### Prerequisites
- ✅ Modules 1-2 (Traditional RAG & Advanced RAG)
- Basic understanding of graphs (nodes, edges)

---

## 📚 Theoretical Foundations

### What is a Knowledge Graph?

A **Knowledge Graph (KG)** is a structured representation of knowledge where:
- **Nodes** represent entities (people, places, concepts)
- **Edges** represent relationships between entities
- **Properties** store additional information about nodes/edges

#### Simple Example:
```
(Python) --[is_a]--> (Programming Language)
(Python) --[created_by]--> (Guido van Rossum)
(Python) --[used_for]--> (Machine Learning)
(Machine Learning) --[requires]--> (Data)
```

This is much richer than just storing text!

---

### Why Knowledge Graphs for RAG?

#### Traditional RAG Limitations:

❌ **No Relationship Understanding**: Can't answer "Who created the language used for ML?"
❌ **Context Loss**: Chunks are isolated, relationships between concepts are lost
❌ **No Reasoning**: Can't infer connections between distant concepts
❌ **Keyword Dependency**: Relies on semantic similarity only

#### Knowledge Graph RAG Advantages:

✅ **Relationship-Aware**: Understands connections between entities
✅ **Multi-Hop Reasoning**: Can traverse graph to answer complex questions
✅ **Contextual**: Preserves document structure and relationships
✅ **Explainable**: Can show the reasoning path through the graph

---

## 🏗️ Knowledge Graph Components

### 1. Entities (Nodes)

**What are entities?**
Entities are the "things" in your knowledge - people, places, organizations, concepts, dates, etc.

**Entity Types:**
- **PERSON**: "Albert Einstein", "Marie Curie"
- **ORGANIZATION**: "Google", "MIT"
- **LOCATION**: "New York", "Silicon Valley"
- **DATE**: "2024-01-15"
- **CONCEPT**: "Machine Learning", "Photosynthesis"
- **PRODUCT**: "iPhone", "ChatGPT"

**Entity Extraction:**
Process of identifying entities in text using:
- Named Entity Recognition (NER)
- LLM-based extraction
- Custom rules/patterns

### 2. Relationships (Edges)

**What are relationships?**
Connections between entities that describe how they're related.

**Common Relationship Types:**
- **CREATED_BY**: Product → Person
- **WORKS_FOR**: Person → Organization
- **LOCATED_IN**: Organization → Location
- **PART_OF**: Concept → Concept
- **HAPPENED_ON**: Event → Date
- **RELATED_TO**: General connection

**Example:**
```
Text: "OpenAI, founded by Sam Altman in San Francisco, developed ChatGPT in 2022."

Extracted Graph:
(OpenAI:ORGANIZATION) --[FOUNDED_BY]--> (Sam Altman:PERSON)
(OpenAI) --[LOCATED_IN]--> (San Francisco:LOCATION)
(OpenAI) --[DEVELOPED]--> (ChatGPT:PRODUCT)
(ChatGPT) --[RELEASED_IN]--> (2022:DATE)
```

### 3. Properties

Additional information stored on nodes or edges:

```python
Node: {
    "id": "openai_1",
    "type": "ORGANIZATION",
    "name": "OpenAI",
    "founded": "2015",
    "industry": "AI"
}

Edge: {
    "type": "FOUNDED_BY",
    "start_date": "2015-12",
    "role": "CEO"
}
```

---

## 🔍 GraphRAG vs Traditional RAG

### Traditional RAG Architecture:
```
Query → Embed → Vector Search → Retrieve Chunks → Generate Answer
```

### GraphRAG Architecture:
```
Query → Embed → Vector Search → Get Entities
       ↓
    Traverse Graph → Find Related Entities/Relationships
       ↓
    Expand Context → Generate Answer
```

### Comparison:

| Feature | Traditional RAG | GraphRAG |
|---------|----------------|----------|
| **Retrieval** | Chunk-based | Entity + Relationship based |
| **Context** | Isolated chunks | Connected knowledge |
| **Reasoning** | Semantic similarity | Graph traversal + similarity |
| **Multi-hop** | ❌ No | ✅ Yes |
| **Explainability** | Low | High (can show path) |
| **Setup Complexity** | Low | Medium-High |
| **Query Speed** | Fast | Medium (depends on graph size) |
| **Best For** | Simple Q&A | Complex reasoning, relationships |

---

## 🗄️ Graph Databases

### What is a Graph Database?

A database optimized for storing and querying graph structures.

#### Traditional DB vs Graph DB:

**Traditional Database (SQL):**
- Stores data in tables with rows/columns
- Relationships via foreign keys
- Joins are expensive for deep relationships
- Not optimized for "friends of friends of friends" queries

**Graph Database:**
- Native graph storage
- Relationships are first-class citizens
- Traversal is fast (O(1) for local neighborhood)
- Perfect for "who knows who" type queries

### Popular Graph Databases:

#### 1. Neo4j
- **Type**: Commercial/Open Source
- **Query Language**: Cypher
- **Best For**: Production, large-scale graphs
- **Pros**: Feature-rich, mature, excellent tooling
- **Cons**: Resource-intensive, learning curve

**Example Cypher Query:**
```cypher
MATCH (person:Person)-[:WORKS_FOR]->(company:Company)
WHERE company.name = "Google"
RETURN person.name
```

#### 2. NetworkX
- **Type**: Python Library
- **Query Language**: Python API
- **Best For**: Prototyping, analysis, small-medium graphs
- **Pros**: Easy to use, great for learning, flexible
- **Cons**: In-memory only, slower for large graphs

**Example NetworkX:**
```python
import networkx as nx

G = nx.Graph()
G.add_edge("Python", "Programming", relationship="IS_A")
neighbors = list(G.neighbors("Python"))
```

#### 3. Others:
- **Amazon Neptune**: Managed, AWS-native
- **ArangoDB**: Multi-model (document + graph)
- **JanusGraph**: Open-source, distributed
- **TigerGraph**: High-performance, analytics-focused

---

## 🔨 Building Knowledge Graphs from Text

### Pipeline Overview:

```
Raw Text → Entity Extraction → Relationship Extraction → Graph Construction → Storage
```

### Step-by-Step Process:

#### 1. Entity Extraction

**Method A: NER (Named Entity Recognition)**
```python
# Using spaCy
import spacy
nlp = spacy.load("en_core_web_sm")

text = "Apple Inc. was founded by Steve Jobs in California."
doc = nlp(text)

for ent in doc.ents:
    print(f"{ent.text} - {ent.label_}")

# Output:
# Apple Inc. - ORG
# Steve Jobs - PERSON
# California - GPE
```

**Method B: LLM-Based Extraction**
```python
# Using GPT/Claude
prompt = f"""
Extract entities from this text:
"{text}"

Format: JSON with entity and type.
"""
# LLM returns structured entities
```

#### 2. Relationship Extraction

**Method A: Rule-Based**
```python
# Pattern: X [verb] Y
patterns = [
    ("founded by", "FOUNDED_BY"),
    ("created by", "CREATED_BY"),
    ("works for", "WORKS_FOR")
]
```

**Method B: LLM-Based** (More Flexible)
```python
prompt = f"""
Given entities: {entities}
Text: "{text}"

Extract relationships between entities.
Format: (entity1, relationship, entity2)
"""
```

#### 3. Graph Construction

```python
import networkx as nx

# Create graph
G = nx.DiGraph()

# Add nodes (entities)
G.add_node("Apple Inc.", type="ORGANIZATION")
G.add_node("Steve Jobs", type="PERSON")

# Add edges (relationships)
G.add_edge("Apple Inc.", "Steve Jobs",
           relationship="FOUNDED_BY",
           year=1976)
```

---

## 🔗 Hybrid: Vector + Graph RAG

### The Best of Both Worlds

Combine vector similarity search with graph traversal:

#### Architecture:
```
1. Query → Vector Search → Find Most Relevant Nodes
2. Graph Traversal → Expand to Related Entities (1-2 hops)
3. Gather Context → From nodes + edges
4. Generate Answer → Using expanded context
```

#### Example Query Flow:

**Question**: "What projects did the founder of OpenAI work on?"

**Step 1 - Vector Search:**
```
Query embedding → Find similar nodes
Result: "OpenAI" (highest similarity)
```

**Step 2 - Entity Identification:**
```
Extract entity from node: "OpenAI"
```

**Step 3 - Graph Traversal:**
```
(OpenAI) --[FOUNDED_BY]--> (Sam Altman)
(Sam Altman) --[WORKED_ON]--> (Y Combinator)
(Sam Altman) --[WORKED_ON]--> (Loopt)
```

**Step 4 - Gather Context:**
```
Context = Info about OpenAI + Sam Altman + His projects
```

**Step 5 - Generate:**
```
LLM generates: "Sam Altman, founder of OpenAI, previously worked on Y Combinator and Loopt..."
```

### Implementation Pattern:

```python
def hybrid_rag_retrieve(query: str, k: int = 3, hops: int = 1):
    # 1. Vector search for initial nodes
    initial_nodes = vector_db.similarity_search(query, k=k)

    # 2. Extract entities from nodes
    entities = extract_entities(initial_nodes)

    # 3. Graph traversal to expand context
    expanded_entities = []
    for entity in entities:
        neighbors = graph.get_neighbors(entity, hops=hops)
        expanded_entities.extend(neighbors)

    # 4. Gather full context
    context = get_context_from_entities(expanded_entities)

    return context
```

---

## 📊 Community Detection & Hierarchical Graphs

### Community Detection

**What is it?**
Grouping nodes into communities (clusters) based on connection density.

**Why useful for RAG?**
- Organize large knowledge bases
- Summarize at different granularities
- Faster traversal (search within community first)

**Algorithms:**
- **Louvain**: Fast, good quality
- **Label Propagation**: Very fast, simple
- **Girvan-Newman**: Hierarchical, slower

**Example:**
```python
import networkx as nx
from networkx.algorithms import community

# Detect communities
communities = community.louvain_communities(G)

# Each community is a set of related entities
# Community 1: {Python, Java, C++} - Programming languages
# Community 2: {ML, DL, NLP} - AI concepts
```

### Hierarchical Graphs

Build graphs at multiple levels of abstraction:

```
Level 3: High-level concepts
   (Technology) --- (Science)

Level 2: Categories
   (Programming) --- (AI) --- (Physics)

Level 1: Specific entities
   (Python) (Java) --- (ML) (DL) --- (Quantum)
```

**Benefits:**
- Answer high-level and detailed questions
- Efficient navigation (start broad, zoom in)
- Summarization at different granularities

---

## 🎯 RAG-Anything Connection

### Why This Module Matters for RAG-Anything

**RAG-Anything (Paper: arxiv:2510.12323)** uses **Dual-Graph Construction**:

1. **Cross-Modal Graph**: Connects entities across modalities
   ```
   (Text Chunk) --[DESCRIBES]--> (Image)
   (Table) --[SUPPORTS]--> (Text Claim)
   (Math Equation) --[DEFINED_IN]--> (Text Section)
   ```

2. **Semantic Graph**: Captures textual relationships
   ```
   (Concept A) --[RELATED_TO]--> (Concept B)
   (Method) --[IMPROVES]--> (Baseline)
   ```

3. **Unified Retrieval**:
   - Query → Find relevant nodes in both graphs
   - Traverse to get multi-modal context
   - Return text + images + tables together

---

## 📋 Module Contents

### Notebooks in this Module:

1. **1-KnowledgeGraphBasics.ipynb**
   - Graph fundamentals
   - Building simple graphs with NetworkX
   - Graph queries and traversal

2. **2-EntityExtraction.ipynb**
   - NER with spaCy
   - LLM-based entity extraction
   - Custom entity types

3. **3-RelationshipMapping.ipynb**
   - Relationship extraction techniques
   - Pattern matching
   - LLM-based relationship detection

4. **4-GraphDatabases.ipynb**
   - Neo4j setup and Cypher queries
   - NetworkX for analysis
   - Graph persistence

5. **5-GraphConstruction.ipynb**
   - End-to-end: Text → Knowledge Graph
   - Handling large documents
   - Graph quality assessment

6. **6-GraphRAG.ipynb**
   - Implementing GraphRAG pipeline
   - Vector + Graph hybrid search
   - Answer generation with graph context

7. **7-HybridVectorGraph.ipynb**
   - Advanced hybrid architectures
   - Performance optimization
   - Production patterns

---

## 🛠️ Tools & Libraries

### Required Installations:

```bash
# Graph libraries
pip install networkx neo4j python-igraph

# NER and text processing
pip install spacy
python -m spacy download en_core_web_sm

# Visualization
pip install matplotlib pyvis

# LangChain graph utilities
pip install langchain-community
```

---

## 🎓 Learning Path

1. **Read this README** thoroughly
2. **Complete notebooks 1-3** (basics and extraction)
3. **Practice with own data** (convert documents to graphs)
4. **Complete notebooks 4-7** (databases and RAG)
5. **Ready for RAG-Anything!** (Project 1)

---

## 📖 Additional Resources

### Papers:
- **Knowledge Graphs**: "Knowledge Graphs" (Hogan et al., 2021)
- **GraphRAG**: Microsoft's GraphRAG paper
- **Entity Linking**: "Entity Linking with LLMs"

### Tutorials:
- [Neo4j Documentation](https://neo4j.com/docs/)
- [NetworkX Tutorial](https://networkx.org/documentation/stable/tutorial.html)
- [spaCy NER Guide](https://spacy.io/usage/linguistic-features#named-entities)

---

## 🚀 Ready to Start?

Open **1-KnowledgeGraphBasics.ipynb** and let's build knowledge graphs!

**Next Module**: [6-MultimodalRAG](../6-MultimodalRAG/README.md) - Handle images, tables, and more

