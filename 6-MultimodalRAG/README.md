# 🖼️ Module 6: Multimodal RAG

## 🎯 Module Overview

Welcome to the **Multimodal RAG** module! This module is **ESSENTIAL** for **RAG-Anything** (Project 1), which processes text, images, tables, and mathematical expressions together.

### What You'll Learn
- ✅ What multimodal AI is and why it matters for RAG
- ✅ Vision embeddings (CLIP, vision transformers)
- ✅ Processing images, tables, and documents together
- ✅ Cross-modal retrieval (search images with text, etc.)
- ✅ Multimodal document understanding
- ✅ Building complete multimodal RAG pipelines

### Prerequisites
- ✅ Modules 1-2 (Traditional RAG & Advanced RAG)
- ✅ Basic understanding of embeddings (Module 1)

---

## 📚 Theoretical Foundations

### What is Multimodal RAG?

**Multimodal RAG** extends traditional RAG to handle **multiple modalities**:
- 📝 **Text**: Documents, paragraphs, sentences
- 🖼️ **Images**: Photos, diagrams, charts
- 📊 **Tables**: Structured data in tabular form
- 🔢 **Mathematical Expressions**: Equations, formulas
- 🎥 **Videos**: Video frames and transcripts (advanced)
- 🔊 **Audio**: Speech, sounds (advanced)

### Why Multimodal RAG?

#### The Real-World Problem:

**Modern knowledge is multimodal:**
- 📄 Scientific papers contain text + images + equations + tables
- 📚 Technical documentation has diagrams + code + screenshots
- 📊 Business reports mix text + charts + data tables
- 🏥 Medical records include text + X-rays + test results

**Traditional RAG fails here because:**
❌ Only processes text
❌ Loses information in images and tables
❌ Can't answer questions like "What does the diagram show?"
❌ Can't correlate text with visual content

---

## 🔍 Understanding Modalities

### 1. Text Modality

**What we already know:**
- Text embeddings (Module 1)
- Semantic similarity
- Vector search

**New consideration for multimodal:**
- Text often **describes** or **refers to** images/tables
- Need to preserve these references
- Context: "As shown in Figure 3..."

### 2. Image Modality

**Types of images in documents:**
- **Photos**: Real-world images
- **Diagrams**: Flowcharts, architecture diagrams
- **Charts/Graphs**: Data visualizations (bar, line, pie charts)
- **Screenshots**: UI/UX, code screenshots
- **Illustrations**: Hand-drawn or artistic representations

**Challenges:**
- How to convert images to embeddings?
- How to make images searchable?
- How to understand image content?
- How to relate images to text?

### 3. Table Modality

**Why tables are special:**
- **Structured data**: Rows and columns
- **Multiple dimensions**: Headers, values, units
- **Rich information**: Numbers, text, relationships

**Challenges:**
- Tables are often images (PDFs)
- Need OCR or table detection
- Preserve structure during embedding
- Answer questions like "What's the value in row 3, column 2?"

### 4. Mathematical Expressions

**Types of math in documents:**
- Inline equations: $E = mc^2$
- Display equations: Complex formulas
- Symbols: Greek letters, operators
- Notation: Summations, integrals

**Challenges:**
- Often rendered as images (LaTeX)
- Need specialized OCR (MathPix, etc.)
- Semantic understanding of formulas

---

## 🧮 Multimodal Embeddings

### Text Embeddings (Review)

```python
text = "A cat sitting on a couch"
text_embedding = embedding_model.encode(text)
# → [0.1, 0.3, -0.2, ...] # 384 dimensions
```

### Image Embeddings

**Challenge**: Convert images to same vector space as text!

**Solution**: **CLIP (Contrastive Language-Image Pre-training)**

#### What is CLIP?

CLIP (by OpenAI) is a model that:
- Understands **both text and images**
- Maps them to the **same embedding space**
- Enables **cross-modal search** (text query → find images)

**How CLIP Works:**
```
Image: [cat on couch] → CLIP Image Encoder → Embedding [0.1, 0.3, ...]
Text: "cat on couch"   → CLIP Text Encoder → Embedding [0.1, 0.3, ...]

→ Similar embeddings! (cosine similarity ≈ 0.9)
```

**Magic**: You can search images with text queries and vice versa!

#### Other Vision Models:

- **BLIP**: Better image understanding
- **Vision Transformers (ViT)**: Strong visual features
- **LLaVA**: Vision + language reasoning
- **GPT-4V/Claude with vision**: Multimodal LLMs

### Table Embeddings

**Approach 1: Convert table to text**
```python
table = """
| Product | Sales | Growth |
|---------|-------|--------|
| A       | 100K  | +15%   |
| B       | 80K   | +5%    |
"""
# Embed as text
table_embedding = text_embedding_model.encode(table)
```

**Approach 2: Structured table embeddings**
- Preserve row/column structure
- Use specialized models (TaBERT, TAPAS)
- Better for table-specific queries

### Cross-Modal Embeddings

**Goal**: Single embedding space for ALL modalities

```
           [SHARED EMBEDDING SPACE]
                     |
        -------------------------
       |            |            |
    [TEXT]      [IMAGE]      [TABLE]
```

**Benefits:**
✅ Query with text, get text + images + tables
✅ Query with image, get related text
✅ Unified retrieval across all content types

---

## 🏗️ Multimodal RAG Architecture

### Traditional RAG (Text Only):
```
Documents → Text Chunks → Text Embeddings → Vector DB
                                                ↓
Query (text) → Embed → Search → Retrieve Chunks → Generate
```

### Multimodal RAG:
```
Documents → [Parse]
              ↓
      -------------------
      |        |        |
    TEXT    IMAGES   TABLES
      ↓        ↓        ↓
   Embed    Embed    Embed
      ↓        ↓        ↓
    ----------------------
            Vector DB
          (all modalities)
              ↓
Query → Embed → Search All → Retrieve Mixed Content → Generate
```

### Key Differences:

| Aspect | Traditional RAG | Multimodal RAG |
|--------|----------------|----------------|
| **Input** | Text only | Text + Images + Tables + More |
| **Parsing** | Simple (text splitter) | Complex (layout analysis) |
| **Embedding** | Single text model | Multiple models per modality |
| **Storage** | Text chunks | Text + image refs + tables |
| **Retrieval** | Text chunks | Mixed modality results |
| **Generation** | Text context | Text + visual context |

---

## 📄 Document Layout Analysis

### The Challenge

Real documents (especially PDFs) have complex layouts:
- Multiple columns
- Mixed text and images
- Tables spanning pages
- Headers, footers, sidebars
- Figure captions

**Problem**: Simple text extraction loses structure!

### Layout Analysis Pipeline

```
PDF/Image → Layout Detection → Element Classification → Structure Extraction
```

#### 1. Layout Detection

**Goal**: Find bounding boxes of all elements

**Tools:**
- **LayoutParser**: Open-source, pre-trained models
- **pdfplumber**: Extract layout from PDFs
- **Tesseract**: OCR with layout
- **Adobe PDF Services**: Commercial, high accuracy

**Output:**
```python
elements = [
    {"type": "text", "bbox": [10, 20, 200, 100], "content": "..."},
    {"type": "image", "bbox": [10, 120, 200, 300]},
    {"type": "table", "bbox": [10, 320, 200, 500]}
]
```

#### 2. Element Classification

**Types to identify:**
- Title
- Section header
- Body text
- Caption
- Footnote
- Table
- Figure/Image
- Equation

#### 3. Reading Order

**Challenge**: What order to read elements in?

**Solutions:**
- Top-to-bottom, left-to-right (simple)
- Column detection (newspapers, papers)
- ML models (LayoutLMv3, etc.)

---

## 🔍 Cross-Modal Retrieval

### What is Cross-Modal Retrieval?

**Search across different modalities:**

1. **Text → Image**: "Show me photos of cats" → [cat images]
2. **Image → Text**: [diagram] → "This shows a neural network architecture"
3. **Text → Table**: "revenue growth" → [sales table]
4. **Table → Text**: [data table] → "The data shows increasing trend"

### Implementation Pattern

```python
def multimodal_search(query, modalities=['text', 'image', 'table'], k=5):
    # 1. Embed query (works for any modality)
    query_embedding = multimodal_encoder.encode(query)

    # 2. Search across all specified modalities
    results = []

    if 'text' in modalities:
        text_results = vector_db.search(
            query_embedding,
            filter={'type': 'text'},
            k=k
        )
        results.extend(text_results)

    if 'image' in modalities:
        image_results = vector_db.search(
            query_embedding,
            filter={'type': 'image'},
            k=k
        )
        results.extend(image_results)

    if 'table' in modalities:
        table_results = vector_db.search(
            query_embedding,
            filter={'type': 'table'},
            k=k
        )
        results.extend(table_results)

    # 3. Rank and return top k overall
    results.sort(key=lambda x: x.score, reverse=True)
    return results[:k]
```

---

## 🖼️ Image Understanding for RAG

### Approach 1: Image Captions

**Generate text description of image:**

```python
# Using BLIP or similar
image = load_image("diagram.png")
caption = image_captioning_model(image)
# → "A flowchart showing data processing pipeline with 5 steps"

# Store caption as text alongside image
doc = {
    "type": "image",
    "image_path": "diagram.png",
    "caption": caption,
    "embedding": clip_model.encode(image)
}
```

**Benefits:**
- Makes images searchable with text
- Can use standard text RAG
- Caption provides context for LLM

### Approach 2: Vision-Language Models

**Use multimodal LLMs directly:**

```python
# GPT-4V, Claude with vision, LLaVA
question = "What does this diagram show?"
answer = vision_llm.query(image, question)
```

**Benefits:**
- Direct visual understanding
- Can answer complex questions about images
- No need for intermediate captions

### Approach 3: Hybrid (Best)

1. **Index**: Use CLIP embeddings for fast search
2. **Caption**: Generate searchable text
3. **Understand**: Use vision LLM for complex queries

---

## 📊 Table Processing

### Step 1: Table Detection

**Find tables in documents:**

```python
# Using pdfplumber
import pdfplumber

with pdfplumber.open("document.pdf") as pdf:
    for page in pdf.pages:
        tables = page.extract_tables()
        for table in tables:
            # Process table
            process_table(table)
```

### Step 2: Table Extraction

**Convert to structured format:**

```python
# Raw table → DataFrame
import pandas as pd

table = [
    ["Product", "Q1", "Q2", "Q3"],
    ["A", "100", "120", "150"],
    ["B", "80", "85", "90"]
]

df = pd.DataFrame(table[1:], columns=table[0])
```

### Step 3: Table Embedding

**Option A: Text serialization**
```python
# Convert to markdown/text
table_text = df.to_markdown()
embedding = text_model.encode(table_text)
```

**Option B: Structured embeddings**
```python
# Use table-specific model
from transformers import TapasForQuestionAnswering

table_embedding = tapas_model.encode_table(df)
```

### Step 4: Table Question Answering

```python
question = "What was the Q2 revenue for Product A?"

# Retrieve relevant table
table = retrieve_table(question)

# Answer question from table
answer = table_qa_model(question, table)
# → "120"
```

---

## 🔢 Mathematical Expression Processing

### Challenge

Math in PDFs is often:
- Rendered as images (LaTeX → PNG)
- Special fonts/symbols
- Complex layout (fractions, superscripts)

### Solution: Math OCR

**Tools:**
- **MathPix**: Commercial, excellent accuracy
- **LaTeX-OCR**: Open source
- **Nougat**: Meta's document understanding model (includes math)

**Process:**
```python
# Image of equation → LaTeX
equation_image = extract_equation("paper.pdf", bbox)
latex = math_ocr(equation_image)
# → "E = mc^2"

# Store both visual and text representation
doc = {
    "type": "equation",
    "latex": latex,
    "image": equation_image,
    "embedding": clip_model.encode(equation_image)
}
```

---

## 🎯 RAG-Anything Connection

### Why This Module Matters for RAG-Anything

**RAG-Anything (Paper: arxiv:2510.12323)** is an **All-in-One Multimodal RAG** system:

**Key Components:**

1. **Multimodal Document Parsing**
   ```
   PDF → Text + Images + Tables + Math (all together)
   ```

2. **Unified Embedding Space**
   ```
   All modalities → Same vector space → Cross-modal search
   ```

3. **Dual-Graph Construction** (combines Module 5 + 6)
   ```
   Cross-Modal Graph: (Text) --[DESCRIBES]--> (Image)
   Semantic Graph: (Concept A) --[RELATES]--> (Concept B)
   ```

4. **Comprehensive Retrieval**
   ```
   Query → Find relevant content across ALL modalities
   ```

---

## 📋 Module Contents

### Notebooks in this Module:

1. **1-MultimodalEmbeddings.ipynb**
   - CLIP fundamentals
   - Text + image embeddings
   - Cross-modal similarity

2. **2-ImageProcessing.ipynb**
   - Image captioning
   - Vision-language models
   - Image search and retrieval

3. **3-TableExtraction.ipynb**
   - Table detection in PDFs
   - Table to structured data
   - Table embeddings

4. **4-DocumentLayoutAnalysis.ipynb**
   - Layout detection
   - Element classification
   - Structure preservation

5. **5-MathematicalExpressions.ipynb**
   - Math OCR
   - LaTeX processing
   - Equation search

6. **6-CrossModalRetrieval.ipynb**
   - Unified search across modalities
   - Ranking mixed results
   - Result presentation

7. **7-MultimodalRAGPipeline.ipynb**
   - End-to-end multimodal RAG
   - Complete implementation
   - Production patterns

---

## 🛠️ Tools & Libraries

### Required Installations:

```bash
# Core multimodal
pip install transformers pillow torch

# CLIP
pip install open-clip-torch

# Document processing
pip install pdfplumber pdf2image layoutparser

# OCR
pip install pytesseract easyocr

# Table processing
pip install pandas tabulate

# Vision models
pip install sentence-transformers

# Optional: Advanced models
pip install lavis-python  # BLIP
```

### API Keys (Optional but Recommended):

- **OpenAI**: GPT-4V for vision understanding
- **Anthropic**: Claude 3 with vision
- **MathPix**: Math OCR (commercial)

---

## 🎓 Learning Path

1. **Read this README** completely
2. **Complete notebooks 1-3** (embeddings, images, tables)
3. **Practice with real PDFs** (scientific papers, reports)
4. **Complete notebooks 4-7** (layout, math, full pipeline)
5. **Ready for RAG-Anything!** (Project 1)

---

## 📖 Additional Resources

### Papers:
- **CLIP**: "Learning Transferable Visual Models From Natural Language Supervision"
- **BLIP**: "BLIP: Bootstrapping Language-Image Pre-training"
- **LayoutLM**: "LayoutLMv3: Pre-training for Document AI"
- **RAG-Anything**: arxiv:2510.12323

### Tools:
- [OpenCLIP Documentation](https://github.com/mlfoundations/open_clip)
- [LayoutParser](https://layout-parser.github.io/)
- [PDFplumber](https://github.com/jsvine/pdfplumber)

---

## ❓ Common Questions

**Q: Can I use multimodal RAG without CLIP?**
A: Yes, but CLIP is the easiest way to get started with cross-modal search. Alternatives: BLIP, vision transformers.

**Q: How do I handle very large images?**
A: Resize/compress before embedding, or crop into patches and embed separately.

**Q: What about video content?**
A: Extract key frames, treat as images. Advanced: video-specific models like Video CLIP.

**Q: Do I need GPU for multimodal RAG?**
A: Recommended for vision models (CLIP, etc.), but CPU works for small-scale.

---

## 🚀 Ready to Start?

Open **1-MultimodalEmbeddings.ipynb** and let's process images, tables, and more!

**Next**: [Module 3-ChainOfThought](../3-ChainOfThought/README.md) - Learn reasoning for multi-agent systems
**Final Project**: [RAG-Anything](../10-FinalProjects/Project1-RAGAnything/README.md)

