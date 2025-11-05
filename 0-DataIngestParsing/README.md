# Module 0: Data Ingestion & Parsing

## Overview

Data ingestion is the foundation of any RAG system. The quality of your RAG outputs heavily depends on how well you can load, parse, and prepare your source documents. This module covers everything from basic text files to complex multi-format documents, databases, and web scraping.

**Why This Matters:**
- 80% of RAG problems stem from poor data ingestion
- Different file formats require different parsing strategies
- Metadata preservation is crucial for retrieval quality
- Proper chunking starts with proper loading

## Learning Objectives

By the end of this module, you will be able to:

1. ✅ Load and parse various document formats (text, PDF, Word, CSV, JSON)
2. ✅ Handle complex document structures (tables, images, multi-column layouts)
3. ✅ Extract and preserve important metadata
4. ✅ Implement web scraping for dynamic content
5. ✅ Connect to and query databases for RAG
6. ✅ Process multimedia content (audio, video transcripts)
7. ✅ Apply best practices for production data pipelines

## Prerequisites

- Basic Python programming
- Understanding of file systems and data formats
- Familiarity with basic data structures (lists, dictionaries)

## Module Structure

### Notebook 1: Basic Data Ingestion
**File:** `1-DataIngestion.ipynb`

**Topics Covered:**
- LangChain Document structure and metadata
- Loading single and multiple text files
- Directory scanning with glob patterns
- CSV and JSON data loading
- Excel spreadsheet processing
- Basic error handling

**Key Concepts:**
- `Document` object structure
- `TextLoader` for simple files
- `DirectoryLoader` for batch processing
- `CSVLoader` for structured data
- `JSONLoader` for nested data

**Practice Exercise:**
Load a directory of mixed file types and create a unified document collection with proper metadata.

### Notebook 2: PDF Document Processing
**File:** `2-PDFIngestion.ipynb`

**Topics Covered:**
- PDF structure and challenges
- PyPDF vs PyMuPDF comparison
- Extracting text, tables, and images
- Handling multi-column layouts
- OCR for scanned PDFs
- Preserving document structure

**Key Concepts:**
- `PyPDFLoader` for standard PDFs
- `PyMuPDFLoader` for advanced features
- `UnstructuredPDFLoader` for complex layouts
- Page-level metadata
- Table extraction strategies

**Practice Exercise:**
Build a PDF processor that extracts text, identifies tables, and maintains document hierarchy.

### Notebook 3: Advanced Data Sources
**File:** `3-AdvancedDataSources.ipynb`

**Topics Covered:**
- Web scraping with BeautifulSoup and Playwright
- Database connections (SQL, MongoDB)
- API integration patterns
- Audio transcription (Whisper)
- Video content extraction
- Real-time data streams

**Key Concepts:**
- `WebBaseLoader` for static sites
- `PlaywrightURLLoader` for dynamic content
- `SQLDatabaseLoader` for databases
- `YoutubeLoader` for video transcripts
- Handling rate limits and authentication

**Practice Exercise:**
Create a multi-source data ingestion pipeline that combines web content, database records, and API data.

### Notebook 4: Document Processing Pipeline
**File:** `4-DataPipeline.ipynb`

**Topics Covered:**
- Building production-ready pipelines
- Error handling and retry logic
- Progress tracking and logging
- Data validation and quality checks
- Incremental updates
- Performance optimization

**Key Concepts:**
- Pipeline design patterns
- Async processing for speed
- Error recovery strategies
- Data quality metrics
- Caching and deduplication

**Practice Exercise:**
Implement a robust data ingestion pipeline with monitoring, error handling, and incremental updates.

## Key LangChain Components

### Document Loaders

LangChain provides 100+ document loaders for different data sources:

```python
from langchain_community.document_loaders import (
    TextLoader,           # Plain text files
    PyPDFLoader,          # PDF documents
    Docx2txtLoader,       # Word documents
    CSVLoader,            # CSV files
    JSONLoader,           # JSON files
    UnstructuredLoader,   # Multi-format (auto-detect)
    WebBaseLoader,        # Web pages
    SQLDatabaseLoader,    # SQL databases
    YoutubeLoader,        # YouTube videos
    GitLoader,            # Git repositories
)
```

### Document Structure

Every document in LangChain has two main components:

```python
from langchain_core.documents import Document

doc = Document(
    page_content="The actual text content that will be embedded and searched",
    metadata={
        "source": "path/to/file.pdf",
        "page": 5,
        "author": "John Doe",
        "date": "2024-01-15",
        "category": "technical"
    }
)
```

**Page Content:** The main text that will be converted to embeddings
**Metadata:** Structured information for filtering, tracking, and context

## Common Data Sources

### 1. Text Files
- **Format:** .txt, .md, .rst
- **Loader:** `TextLoader`, `DirectoryLoader`
- **Challenges:** Encoding issues, large files
- **Best for:** Documentation, articles, notes

### 2. PDF Documents
- **Format:** .pdf
- **Loader:** `PyPDFLoader`, `PyMuPDFLoader`, `UnstructuredPDFLoader`
- **Challenges:** Scanned PDFs, tables, images, multi-column layouts
- **Best for:** Reports, academic papers, manuals

### 3. Word Documents
- **Format:** .docx, .doc
- **Loader:** `Docx2txtLoader`, `UnstructuredWordDocumentLoader`
- **Challenges:** Formatting preservation, embedded objects
- **Best for:** Business documents, templates

### 4. Spreadsheets
- **Format:** .csv, .xlsx, .xls
- **Loader:** `CSVLoader`, `UnstructuredExcelLoader`
- **Challenges:** Structured vs. unstructured data, multiple sheets
- **Best for:** Tabular data, reports, datasets

### 5. JSON/XML
- **Format:** .json, .xml
- **Loader:** `JSONLoader`, `UnstructuredXMLLoader`
- **Challenges:** Nested structures, schema variations
- **Best for:** API responses, configuration files, structured data

### 6. Web Pages
- **Format:** HTML
- **Loader:** `WebBaseLoader`, `SeleniumURLLoader`, `PlaywrightURLLoader`
- **Challenges:** Dynamic content, authentication, rate limiting
- **Best for:** Documentation sites, blogs, knowledge bases

### 7. Databases
- **Format:** SQL, NoSQL
- **Loader:** `SQLDatabaseLoader`, Custom loaders
- **Challenges:** Query optimization, connection management
- **Best for:** Structured enterprise data

### 8. Multimedia
- **Format:** .mp3, .mp4, .wav
- **Loader:** `YoutubeLoader`, `OpenAIWhisperParser`
- **Challenges:** Transcription accuracy, processing time
- **Best for:** Podcasts, videos, audio content

## Best Practices

### 1. Metadata Strategy

**Always Include:**
- `source`: Original file path or URL
- `timestamp`: When the document was loaded
- `chunk_id`: Unique identifier for each chunk

**Consider Including:**
- `author`: Document creator
- `date_created`: Original creation date
- `category`: Document classification
- `language`: Content language
- `version`: Document version

**Example:**
```python
loader = PyPDFLoader("document.pdf")
docs = loader.load()

for doc in docs:
    doc.metadata.update({
        "loaded_at": datetime.now().isoformat(),
        "source_type": "pdf",
        "processing_version": "1.0"
    })
```

### 2. Error Handling

Always wrap loaders in try-except blocks:

```python
def safe_load(file_path):
    try:
        loader = PyPDFLoader(file_path)
        return loader.load()
    except Exception as e:
        logger.error(f"Failed to load {file_path}: {e}")
        return []
```

### 3. Encoding Management

Be explicit about encoding:

```python
loader = TextLoader(file_path, encoding='utf-8')
```

Common encodings: `utf-8`, `latin-1`, `cp1252`

### 4. Large File Handling

Use lazy loading for large files:

```python
loader = PyPDFLoader("large_file.pdf")
for page in loader.lazy_load():
    process_page(page)  # Process one page at a time
```

### 5. Validation

Always validate loaded data:

```python
def validate_document(doc):
    assert len(doc.page_content) > 0, "Empty content"
    assert "source" in doc.metadata, "Missing source metadata"
    return True
```

### 6. Progress Tracking

Show progress for batch operations:

```python
from tqdm import tqdm

files = glob.glob("data/**/*.pdf")
docs = []
for file in tqdm(files, desc="Loading PDFs"):
    docs.extend(load_pdf(file))
```

## Common Pitfalls

### ❌ Ignoring Encoding Issues
```python
# Bad: Default encoding might fail
loader = TextLoader("file.txt")
```

```python
# Good: Explicit encoding
loader = TextLoader("file.txt", encoding='utf-8')
```

### ❌ Loading Everything at Once
```python
# Bad: Memory issues with large datasets
all_docs = [load_file(f) for f in huge_file_list]
```

```python
# Good: Generator pattern
def load_incrementally(files):
    for file in files:
        yield load_file(file)
```

### ❌ Poor Metadata
```python
# Bad: No metadata
doc = Document(page_content=text)
```

```python
# Good: Rich metadata
doc = Document(
    page_content=text,
    metadata={
        "source": file_path,
        "page": page_num,
        "loaded_at": timestamp
    }
)
```

### ❌ No Error Handling
```python
# Bad: One failure stops everything
docs = [PyPDFLoader(f).load() for f in files]
```

```python
# Good: Continue on errors
docs = []
for f in files:
    try:
        docs.extend(PyPDFLoader(f).load())
    except Exception as e:
        logger.error(f"Failed: {f}, Error: {e}")
```

## Performance Tips

### 1. Parallel Processing
```python
from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(max_workers=4) as executor:
    docs = list(executor.map(load_file, file_paths))
```

### 2. Caching
```python
from functools import lru_cache

@lru_cache(maxsize=100)
def load_file_cached(file_path):
    return TextLoader(file_path).load()
```

### 3. Batch Loading
```python
# Load multiple files at once
loader = DirectoryLoader(
    "data/",
    glob="**/*.txt",
    show_progress=True,
    use_multithreading=True
)
docs = loader.load()
```

## Tools & Libraries

### Core LangChain
- `langchain_core`: Document types and interfaces
- `langchain_community`: 100+ document loaders

### PDF Processing
- `PyPDF2`: Basic PDF reading
- `pymupdf (fitz)`: Advanced PDF features
- `pdfplumber`: Table extraction
- `unstructured`: Multi-format parsing

### Document Processing
- `python-docx`: Word documents
- `openpyxl`: Excel files
- `beautifulsoup4`: HTML parsing
- `lxml`: XML processing

### Web Scraping
- `requests`: HTTP client
- `selenium`: Browser automation
- `playwright`: Modern browser automation
- `scrapy`: Web scraping framework

### OCR
- `pytesseract`: Tesseract OCR wrapper
- `easyocr`: Deep learning OCR
- `pdf2image`: PDF to image conversion

### Audio/Video
- `openai-whisper`: Speech-to-text
- `pydub`: Audio processing
- `youtube-dl`: YouTube downloader

## Datasets for Practice

This module includes sample datasets in `/data/`:

- **text_files/**: Various text documents (4 files)
- **pdf_files/**: Sample PDF documents (technical papers, reports)
- **csv_files/**: Product catalog, sales data
- **json_files/**: Company data, API responses
- **word_files/**: Business documents

## Next Steps

After completing this module, you should:

1. ✅ Be comfortable loading any common file format
2. ✅ Understand metadata importance and structure
3. ✅ Know how to handle errors gracefully
4. ✅ Be ready to build production data pipelines

**Continue to Module 1: Traditional RAG** to learn how to embed, store, and retrieve these documents efficiently.

## Additional Resources

### Documentation
- [LangChain Document Loaders](https://python.langchain.com/docs/modules/data_connection/document_loaders/)
- [Unstructured.io Docs](https://unstructured-io.github.io/unstructured/)
- [PyMuPDF Documentation](https://pymupdf.readthedocs.io/)

### Tutorials
- [Web Scraping with Playwright](https://playwright.dev/python/)
- [PDF Processing Best Practices](https://realpython.com/pdf-python/)
- [Building Data Pipelines](https://realpython.com/pandas-data-pipelines/)

### Papers
- "Document Understanding with Layout Analysis" (2023)
- "Best Practices for Data Ingestion in RAG Systems" (2024)

## FAQ

**Q: Which PDF loader should I use?**
A: Start with `PyPDFLoader` for simple PDFs. Use `PyMuPDFLoader` for better text extraction and `UnstructuredPDFLoader` for complex layouts with tables and images.

**Q: How do I handle encoding errors?**
A: Try `utf-8` first. If that fails, try `latin-1` or `cp1252`. Use `chardet` to auto-detect encoding:
```python
import chardet
with open(file, 'rb') as f:
    result = chardet.detect(f.read())
encoding = result['encoding']
```

**Q: Should I load all documents into memory?**
A: No for large datasets. Use lazy loading or process in batches to avoid memory issues.

**Q: How do I handle password-protected PDFs?**
A: Use PyMuPDF with password:
```python
import fitz
doc = fitz.open("file.pdf")
doc.authenticate("password")
```

**Q: What about images in documents?**
A: Use `UnstructuredLoader` with `mode="elements"` to extract images separately, or use multimodal embeddings (covered in Module 6).

**Q: How to handle rate limiting when scraping?**
A: Add delays between requests:
```python
import time
time.sleep(1)  # 1 second delay
```
Use retry logic with exponential backoff for robust scraping.

---

**Ready to get started?** Open `1-DataIngestion.ipynb` to begin!
