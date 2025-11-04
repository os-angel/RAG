# 🎯 Final Project 1: RAG-Anything
## All-in-One Multimodal RAG Framework

---

## 📄 Paper Information

**Title**: RAG-Anything: All-in-One RAG Framework
**Authors**: Zirui Guo, Xubin Ren, Lingrui Xu, Jiahao Zhang, Chao Huang
**Published**: October 14, 2025
**ArXiv**: [2510.12323](https://arxiv.org/abs/2510.12323)

---

## 🎯 Project Overview

**RAG-Anything** is a unified framework that enables **comprehensive knowledge retrieval across all modalities** - text, images, tables, and mathematical expressions - within a single, cohesive system.

### The Problem It Solves

**Current RAG Limitations:**
- ❌ **Text-Only**: Existing RAG systems only process textual content
- ❌ **Information Loss**: Visual elements, tables, and equations are ignored
- ❌ **Fragmented**: Can't understand relationships between different content types
- ❌ **Incomplete Answers**: Missing critical information from non-text sources

**Real-World Example:**
```
Question: "What is the architecture shown in Figure 3 and how does it compare to the baseline in Table 2?"

Traditional RAG: ❌ Can only retrieve text, misses figure and table
RAG-Anything: ✅ Retrieves figure, table, and related text together
```

---

## 🏗️ Core Architecture

### Key Innovation: Dual-Graph Construction

RAG-Anything uses **two interconnected graphs** to represent multimodal knowledge:

#### 1. Cross-Modal Relationship Graph (CRG)
**Purpose**: Captures relationships **between different modalities**

```
     [Text Chunk 1]
           |
    [describes]
           ↓
       [Image 1] --------[supports]------→ [Table 1]
           |                                    |
    [contains]                            [defines]
           ↓                                    ↓
       [Equation 1]                        [Text Chunk 2]
```

**Example Relationships:**
- Text → Image: "describes", "references", "explains"
- Image → Table: "supports", "visualizes", "summarizes"
- Table → Text: "defines", "quantifies"
- Equation → Text: "formulates", "expressed_in"

#### 2. Textual Semantic Graph (TSG)
**Purpose**: Captures relationships **within text** (concepts, entities)

```
   [Machine Learning] --------[is_type_of]-------→ [AI]
           |
     [uses]
           ↓
       [Neural Networks] ----[includes]----→ [CNN] → [Transformers]
           |
    [requires]
           ↓
        [Data]
```

**Example Relationships:**
- is_type_of, part_of, uses, requires
- similar_to, related_to, contrasts_with

---

## 📊 RAG-Anything Pipeline

### End-to-End Workflow:

```
┌─────────────────────────────────────────────────────────────┐
│                   1. DOCUMENT INGESTION                     │
├─────────────────────────────────────────────────────────────┤
│  PDF/Document → Layout Analysis → Extract All Modalities    │
│                                                             │
│  Outputs:                                                   │
│  ├── Text chunks                                           │
│  ├── Images (with bounding boxes)                          │
│  ├── Tables (structured data)                              │
│  └── Equations (LaTeX + images)                            │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│               2. MULTIMODAL EMBEDDING                       │
├─────────────────────────────────────────────────────────────┤
│  Each modality gets embedded:                               │
│  ├── Text: Sentence Transformers / OpenAI                   │
│  ├── Images: CLIP vision encoder                           │
│  ├── Tables: Table embedding (structured)                   │
│  └── Math: LaTeX + OCR → CLIP                              │
│                                                             │
│  All embeddings mapped to SHARED VECTOR SPACE               │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│            3. DUAL-GRAPH CONSTRUCTION                       │
├─────────────────────────────────────────────────────────────┤
│  A. Cross-Modal Graph (CRG):                                │
│     - Detect references: "Figure 3", "Table 2"              │
│     - Extract spatial relationships (document layout)       │
│     - Identify captions and labels                          │
│     - Create cross-modal edges                              │
│                                                             │
│  B. Textual Semantic Graph (TSG):                           │
│     - Entity extraction (NER)                               │
│     - Relationship extraction                               │
│     - Concept linking                                       │
│     - Build semantic network                                │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│              4. UNIFIED STORAGE                             │
├─────────────────────────────────────────────────────────────┤
│  Vector Database (e.g., Chroma):                            │
│  ├── Store all embeddings                                   │
│  ├── Metadata: modality type, source, bbox, etc.           │
│  └── Enable cross-modal search                              │
│                                                             │
│  Graph Database (e.g., Neo4j / NetworkX):                   │
│  ├── Store both graphs (CRG + TSG)                          │
│  ├── Enable graph traversal                                 │
│  └── Support multi-hop reasoning                            │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│               5. RETRIEVAL (Query Time)                     │
├─────────────────────────────────────────────────────────────┤
│  Query: "Explain the architecture in Figure 3"              │
│                                                             │
│  Step 1 - Vector Search:                                    │
│    Embed query → Search all modalities → Top-k nodes        │
│                                                             │
│  Step 2 - Graph Expansion:                                  │
│    For each retrieved node:                                 │
│    ├── Traverse CRG → Find related images, tables          │
│    └── Traverse TSG → Find related concepts                │
│                                                             │
│  Step 3 - Context Assembly:                                 │
│    Combine: Text + Referenced Images + Related Tables       │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│               6. GENERATION                                 │
├─────────────────────────────────────────────────────────────┤
│  Multimodal LLM (GPT-4V, Claude 3, etc.):                  │
│  ├── Input: Query + Retrieved multimodal context           │
│  ├── Processing: Understand text + vision + structure      │
│  └── Output: Comprehensive answer with references          │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔑 Key Components Explained

### Component 1: Document Parser

**Objective**: Extract all elements from complex documents

**Implementation:**
```python
class MultimodalDocumentParser:
    def parse(self, document_path: str) -> Dict:
        """
        Parse document and extract all modalities.

        Returns:
        {
            'text_chunks': [...],
            'images': [{
                'image': PIL.Image,
                'bbox': [x, y, w, h],
                'caption': str,
                'page': int
            }],
            'tables': [{
                'data': pd.DataFrame,
                'bbox': [x, y, w, h],
                'caption': str
            }],
            'equations': [{
                'latex': str,
                'image': PIL.Image,
                'context': str
            }]
        }
        """
        # Layout detection
        layout = self.layout_detector.detect(document_path)

        # Extract each modality
        text = self.extract_text(layout)
        images = self.extract_images(layout)
        tables = self.extract_tables(layout)
        equations = self.extract_equations(layout)

        return {
            'text_chunks': text,
            'images': images,
            'tables': tables,
            'equations': equations
        }
```

**Tools Used:**
- **LayoutParser**: Layout detection
- **pdfplumber**: Text and table extraction
- **Pillow/pdf2image**: Image extraction
- **MathPix/LaTeX-OCR**: Equation extraction

---

### Component 2: Multimodal Embedder

**Objective**: Convert all modalities to shared embedding space

```python
class MultimodalEmbedder:
    def __init__(self):
        # Text embeddings
        self.text_model = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-mpnet-base-v2"
        )

        # Image/multimodal embeddings
        self.clip_model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32")
        self.clip_processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")

    def embed_text(self, text: str) -> List[float]:
        """Embed text content."""
        return self.text_model.embed_query(text)

    def embed_image(self, image: PIL.Image) -> List[float]:
        """Embed image using CLIP."""
        inputs = self.clip_processor(images=image, return_tensors="pt")
        image_features = self.clip_model.get_image_features(**inputs)
        return image_features[0].tolist()

    def embed_table(self, table: pd.DataFrame) -> List[float]:
        """Embed table (convert to markdown first)."""
        table_text = table.to_markdown()
        return self.embed_text(table_text)

    def embed_equation(self, latex: str, image: PIL.Image = None) -> List[float]:
        """Embed equation using LaTeX text or image."""
        if latex:
            return self.embed_text(f"Mathematical equation: {latex}")
        elif image:
            return self.embed_image(image)
```

---

### Component 3: Dual-Graph Builder

**Objective**: Construct CRG and TSG from parsed content

```python
class DualGraphBuilder:
    def __init__(self):
        self.crg = nx.DiGraph()  # Cross-Modal Relationship Graph
        self.tsg = nx.DiGraph()  # Textual Semantic Graph

    def build_crg(self, parsed_doc: Dict):
        """
        Build Cross-Modal Relationship Graph.

        Detects:
        - Text references to figures/tables ("Figure 3", "Table 2")
        - Captions linking text to images
        - Spatial proximity (layout-based relationships)
        """
        # Add nodes for all elements
        for chunk in parsed_doc['text_chunks']:
            self.crg.add_node(chunk['id'], type='text', content=chunk['text'])

        for img in parsed_doc['images']:
            self.crg.add_node(img['id'], type='image', bbox=img['bbox'])

        for table in parsed_doc['tables']:
            self.crg.add_node(table['id'], type='table', data=table['data'])

        # Detect references and create edges
        for chunk in parsed_doc['text_chunks']:
            # Find references like "Figure 3", "Table 2"
            references = self.extract_references(chunk['text'])

            for ref in references:
                ref_node = self.find_node_by_reference(ref)
                if ref_node:
                    self.crg.add_edge(
                        chunk['id'],
                        ref_node,
                        relationship='references'
                    )

        # Add spatial relationships
        self.add_spatial_relationships(parsed_doc)

    def build_tsg(self, text_chunks: List[str]):
        """
        Build Textual Semantic Graph.

        Extracts:
        - Entities (NER)
        - Relationships between entities
        - Concept hierarchies
        """
        # Entity extraction
        for chunk in text_chunks:
            entities = self.extract_entities(chunk)

            for entity in entities:
                self.tsg.add_node(
                    entity['id'],
                    type=entity['type'],
                    name=entity['text']
                )

            # Relationship extraction
            relationships = self.extract_relationships(chunk, entities)

            for rel in relationships:
                self.tsg.add_edge(
                    rel['source'],
                    rel['target'],
                    relationship=rel['type']
                )
```

**Relationship Detection Methods:**

1. **Reference Detection** (for CRG):
```python
import re

def extract_references(text: str) -> List[Dict]:
    """Extract figure/table references."""
    patterns = [
        r'Figure (\d+)',
        r'Fig\. (\d+)',
        r'Table (\d+)',
        r'Equation (\d+)',
        r'Eq\. (\d+)'
    ]

    references = []
    for pattern in patterns:
        matches = re.finditer(pattern, text, re.IGNORECASE)
        for match in matches:
            references.append({
                'type': match.group(0).split()[0].lower(),
                'number': int(match.group(1)),
                'position': match.start()
            })

    return references
```

2. **Entity & Relationship Extraction** (for TSG):
```python
# Using LLM for extraction
def extract_entities_and_relations(text: str) -> Dict:
    prompt = f"""
    Extract entities and relationships from this text:

    "{text}"

    Return JSON:
    {{
        "entities": [
            {{"text": "entity name", "type": "PERSON|ORG|CONCEPT|..."}},
            ...
        ],
        "relationships": [
            {{"source": "entity1", "target": "entity2", "type": "relationship_type"}},
            ...
        ]
    }}
    """

    response = llm.generate(prompt)
    return json.loads(response)
```

---

### Component 4: Unified Retriever

**Objective**: Search across both vector DB and graphs

```python
class RAGAnythingRetriever:
    def __init__(self, vector_db, crg, tsg):
        self.vector_db = vector_db
        self.crg = crg  # Cross-Modal Graph
        self.tsg = tsg  # Textual Semantic Graph

    def retrieve(self, query: str, k: int = 5, expand_hops: int = 1) -> Dict:
        """
        Unified retrieval across all modalities.

        Steps:
        1. Vector search → Initial nodes
        2. Graph expansion → Related nodes
        3. Assembly → Complete context
        """
        # Step 1: Vector similarity search (all modalities)
        initial_results = self.vector_db.similarity_search(query, k=k)

        # Step 2: Expand using graphs
        expanded_context = {
            'text': [],
            'images': [],
            'tables': [],
            'equations': []
        }

        for result in initial_results:
            node_id = result.metadata['id']

            # Expand via CRG (cross-modal)
            crg_neighbors = self.get_neighbors(self.crg, node_id, hops=expand_hops)

            # Expand via TSG (semantic)
            tsg_neighbors = self.get_neighbors(self.tsg, node_id, hops=expand_hops)

            # Collect all nodes by type
            all_nodes = crg_neighbors + tsg_neighbors

            for node in all_nodes:
                node_type = node['type']
                if node_type == 'text':
                    expanded_context['text'].append(node)
                elif node_type == 'image':
                    expanded_context['images'].append(node)
                elif node_type == 'table':
                    expanded_context['tables'].append(node)
                elif node_type == 'equation':
                    expanded_context['equations'].append(node)

        return expanded_context

    def get_neighbors(self, graph, node_id: str, hops: int = 1) -> List:
        """Get neighbors up to N hops away."""
        neighbors = []
        visited = {node_id}
        current_level = [node_id]

        for _ in range(hops):
            next_level = []
            for node in current_level:
                for neighbor in graph.neighbors(node):
                    if neighbor not in visited:
                        neighbors.append({
                            'id': neighbor,
                            'type': graph.nodes[neighbor]['type'],
                            'data': graph.nodes[neighbor]
                        })
                        visited.add(neighbor)
                        next_level.append(neighbor)
            current_level = next_level

        return neighbors
```

---

### Component 5: Multimodal Generator

**Objective**: Generate answers using multimodal context

```python
class MultimodalGenerator:
    def __init__(self, llm_with_vision):
        """Initialize with multimodal LLM (GPT-4V, Claude 3, etc.)"""
        self.llm = llm_with_vision

    def generate(self, query: str, context: Dict) -> str:
        """
        Generate answer using multimodal context.

        Args:
            query: User question
            context: Dict with text, images, tables, equations

        Returns:
            Generated answer with citations
        """
        # Build prompt with all modalities
        prompt = self.build_multimodal_prompt(query, context)

        # Generate answer
        answer = self.llm.generate(prompt)

        # Add citations
        answer_with_citations = self.add_citations(answer, context)

        return answer_with_citations

    def build_multimodal_prompt(self, query: str, context: Dict) -> Dict:
        """Construct prompt with text + images."""

        # Text context
        text_context = "\\n\\n".join([
            chunk['content'] for chunk in context['text'][:3]
        ])

        # Table context (as markdown)
        table_context = "\\n\\n".join([
            f"Table: {table['data'].to_markdown()}"
            for table in context['tables']
        ])

        prompt_text = f"""
        Answer the following question using the provided context.

        Context:
        {text_context}

        Tables:
        {table_context}

        Question: {query}

        Instructions:
        - Use information from text, images, and tables
        - Cite sources (e.g., "According to Figure 2...")
        - If information is insufficient, say so

        Answer:
        """

        # Include images
        images = [img['image'] for img in context['images'][:3]]

        return {
            'text': prompt_text,
            'images': images
        }
```

---

## 📁 Project Structure

```
Project1-RAGAnything/
├── README.md (this file)
│
├── notebooks/
│   ├── 1-DualGraphConstruction.ipynb
│   ├── 2-CrossModalKnowledgeGraph.ipynb
│   ├── 3-UnifiedRetrieval.ipynb
│   ├── 4-RAGAnything-Pipeline.ipynb
│   └── 5-CompleteDemo.ipynb
│
├── app/
│   ├── main.py                          # Main application
│   ├── parser.py                        # Document parser
│   ├── embedder.py                      # Multimodal embedder
│   ├── dual_graph.py                    # Graph construction
│   ├── retriever.py                     # Unified retriever
│   ├── generator.py                     # Multimodal generator
│   ├── requirements.txt
│   └── config.yaml
│
├── data/
│   ├── sample_papers/                   # Sample scientific papers
│   └── processed/                       # Processed outputs
│
└── tests/
    └── test_pipeline.py
```

---

## 🚀 Getting Started

### Prerequisites

**Modules to Complete:**
- ✅ Module 5: Knowledge Graphs (graph construction, Neo4j)
- ✅ Module 6: Multimodal RAG (CLIP, image processing, table extraction)

**Skills Required:**
- Understanding of knowledge graphs
- Familiarity with multimodal embeddings
- Experience with vector databases

### Installation

```bash
# Core dependencies
pip install langchain langchain-community langchain-openai
pip install transformers torch pillow
pip install open-clip-torch
pip install networkx neo4j
pip install pdfplumber pdf2image layoutparser
pip install chromadb faiss-cpu

# Optional: Advanced features
pip install pytesseract easyocr
pip install lavis-python  # BLIP
```

### Quick Start

```python
from app.main import RAGAnything

# Initialize
rag = RAGAnything(
    vector_db_path="./data/vector_db",
    graph_db_path="./data/graph_db"
)

# Index a document
rag.index_document("path/to/scientific_paper.pdf")

# Query
result = rag.query("What is the proposed architecture in Figure 3?")

print(result['answer'])
# Also returns: retrieved images, tables, citations
```

---

## 📊 Expected Results

### Evaluation Metrics

1. **Retrieval Accuracy**:
   - Precision@K: % of retrieved items that are relevant
   - Recall@K: % of relevant items that are retrieved
   - **Target**: >85% for multimodal queries

2. **Cross-Modal Performance**:
   - Text→Image retrieval accuracy
   - Image→Text retrieval accuracy
   - **Target**: >80% alignment

3. **Answer Quality**:
   - Faithfulness: Answer grounded in retrieved content
   - Completeness: Uses all relevant modalities
   - **Target**: >90% faithfulness

4. **Graph Quality**:
   - Edge accuracy: % of correct relationships
   - Coverage: % of references detected
   - **Target**: >75% reference coverage

---

## 🎓 Learning Objectives

By completing this project, you will:

1. ✅ Understand dual-graph architecture for multimodal RAG
2. ✅ Implement cross-modal relationship detection
3. ✅ Build unified retrieval systems
4. ✅ Handle complex document structures
5. ✅ Integrate multiple AI models (CLIP, LLMs, NER)
6. ✅ Evaluate multimodal RAG systems

---

## 📚 Next Steps

After completing RAG-Anything:

1. **Optimize**: Improve graph construction accuracy
2. **Scale**: Handle larger document collections
3. **Extend**: Add video/audio modalities
4. **Deploy**: Create production API
5. **Research**: Read the original paper in depth

---

## 🤝 Contributing

Ideas for extensions:
- [ ] Video frame processing
- [ ] Audio transcript integration
- [ ] Real-time document updates
- [ ] Interactive visualization of dual graphs
- [ ] Batch processing pipeline

---

## 📖 References

- **Paper**: [RAG-Anything: All-in-One RAG Framework](https://arxiv.org/abs/2510.12323)
- **CLIP**: [Learning Transferable Visual Models](https://arxiv.org/abs/2103.00020)
- **GraphRAG**: [Graph-based RAG](https://microsoft.github.io/graphrag/)

---

**Ready to build the future of multimodal RAG?** 🚀

Start with notebook **1-DualGraphConstruction.ipynb**!

