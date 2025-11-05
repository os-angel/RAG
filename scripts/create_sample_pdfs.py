"""
Script to create sample PDF files for Module 0
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors
import os

# Create output directory
output_dir = "/home/user/RAG/data/pdf_files"
os.makedirs(output_dir, exist_ok=True)

# PDF 1: Simple Technical Document
def create_technical_doc():
    filename = os.path.join(output_dir, "technical_overview.pdf")
    doc = SimpleDocTemplate(filename, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []

    # Title
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#2E86AB'),
        spaceAfter=30,
    )
    title = Paragraph("Introduction to Large Language Models", title_style)
    story.append(title)
    story.append(Spacer(1, 0.2*inch))

    # Content
    content = """
    <b>What are Large Language Models (LLMs)?</b><br/>
    <br/>
    Large Language Models are deep learning models trained on vast amounts of text data
    to understand and generate human-like text. These models have revolutionized natural
    language processing and are the foundation of modern AI applications.<br/>
    <br/>
    <b>Key Characteristics:</b><br/>
    <br/>
    1. <b>Scale:</b> LLMs contain billions of parameters (GPT-3 has 175B, GPT-4 has over 1T)
    <br/>
    2. <b>Pre-training:</b> Trained on diverse internet text before fine-tuning
    <br/>
    3. <b>Transfer Learning:</b> Can adapt to new tasks with minimal examples
    <br/>
    4. <b>Emergent Abilities:</b> Display unexpected capabilities as they scale
    <br/>
    <br/>
    <b>Popular LLM Architectures:</b><br/>
    <br/>
    The Transformer architecture, introduced in 2017, forms the basis of most modern LLMs.
    Key innovations include self-attention mechanisms, positional encoding, and parallel
    processing capabilities that enable efficient training on massive datasets.<br/>
    <br/>
    <b>Applications in Industry:</b><br/>
    <br/>
    - Customer service chatbots and virtual assistants<br/>
    - Content generation for marketing and creative writing<br/>
    - Code completion and programming assistance<br/>
    - Document summarization and information extraction<br/>
    - Language translation and multilingual communication<br/>
    - Educational tutoring and personalized learning<br/>
    <br/>
    <b>Challenges and Limitations:</b><br/>
    <br/>
    Despite their impressive capabilities, LLMs face several challenges including
    hallucinations (generating false information), bias from training data, lack of
    real-world grounding, high computational costs, and difficulties with reasoning
    and factual accuracy. Retrieval-Augmented Generation (RAG) addresses some of
    these limitations by grounding LLM outputs in retrieved factual information.<br/>
    """

    para = Paragraph(content, styles['BodyText'])
    story.append(para)

    # Build PDF
    doc.build(story)
    print(f"Created: {filename}")

# PDF 2: Document with Table
def create_document_with_table():
    filename = os.path.join(output_dir, "llm_comparison.pdf")
    doc = SimpleDocTemplate(filename, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []

    # Title
    title = Paragraph("LLM Model Comparison 2024", styles['Heading1'])
    story.append(title)
    story.append(Spacer(1, 0.3*inch))

    # Introduction
    intro = Paragraph(
        "The following table compares major Large Language Models based on their "
        "key specifications and capabilities as of 2024. These models represent "
        "the state-of-the-art in natural language processing and understanding.",
        styles['BodyText']
    )
    story.append(intro)
    story.append(Spacer(1, 0.2*inch))

    # Table data
    data = [
        ['Model', 'Parameters', 'Context Window', 'Release Date', 'Key Feature'],
        ['GPT-4', '~1.76T', '128K tokens', 'Mar 2023', 'Multimodal'],
        ['Claude 3 Opus', 'Unknown', '200K tokens', 'Mar 2024', 'Long context'],
        ['Gemini Ultra', '~1.56T', '1M tokens', 'Dec 2023', 'Multimodal'],
        ['Llama 3 70B', '70B', '8K tokens', 'Apr 2024', 'Open source'],
        ['Mistral Large', '~150B', '32K tokens', 'Feb 2024', 'Fast inference'],
        ['Command R+', '104B', '128K tokens', 'Mar 2024', 'RAG optimized'],
    ]

    # Create table
    table = Table(data, colWidths=[1.5*inch, 1.2*inch, 1.3*inch, 1.2*inch, 1.5*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2E86AB')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTSIZE', (0, 1), (-1, -1), 10),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey]),
    ]))

    story.append(table)
    story.append(Spacer(1, 0.3*inch))

    # Notes
    notes = Paragraph(
        "<b>Notes:</b> Parameter counts for some models are estimates or undisclosed. "
        "Context windows refer to maximum input tokens. All models support English "
        "and most support multiple languages. Performance varies by task and use case.",
        styles['BodyText']
    )
    story.append(notes)

    # Build PDF
    doc.build(story)
    print(f"Created: {filename}")

# PDF 3: Multi-page Research Paper Style
def create_research_paper():
    filename = os.path.join(output_dir, "rag_research_summary.pdf")
    doc = SimpleDocTemplate(filename, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []

    # Title Page
    title = Paragraph("Retrieval-Augmented Generation: A Comprehensive Survey",
                     styles['Title'])
    story.append(Spacer(1, 2*inch))
    story.append(title)
    story.append(Spacer(1, 0.5*inch))

    authors = Paragraph("<i>Survey Paper - January 2024</i>", styles['Heading3'])
    story.append(authors)
    story.append(PageBreak())

    # Abstract
    abstract_title = Paragraph("<b>Abstract</b>", styles['Heading2'])
    story.append(abstract_title)
    story.append(Spacer(1, 0.1*inch))

    abstract_text = """
    Retrieval-Augmented Generation (RAG) has emerged as a powerful paradigm for
    enhancing Large Language Models with external knowledge. This survey provides
    a comprehensive overview of RAG systems, covering fundamental concepts,
    architectural patterns, optimization techniques, and real-world applications.
    We analyze over 150 papers published between 2020-2024, identifying key trends
    and open challenges in the field.
    """
    story.append(Paragraph(abstract_text, styles['BodyText']))
    story.append(Spacer(1, 0.3*inch))

    # Introduction
    intro_title = Paragraph("<b>1. Introduction</b>", styles['Heading2'])
    story.append(intro_title)
    story.append(Spacer(1, 0.1*inch))

    intro_text = """
    Large Language Models (LLMs) have demonstrated remarkable capabilities in
    natural language understanding and generation. However, they face several
    limitations: knowledge cutoffs, hallucination of facts, inability to access
    private or recent information, and lack of attribution for generated content.
    <br/><br/>
    Retrieval-Augmented Generation addresses these limitations by augmenting the
    generation process with relevant information retrieved from external knowledge
    sources. The RAG paradigm typically consists of three main stages:
    <br/><br/>
    1. <b>Indexing:</b> Documents are processed, embedded, and stored in a vector database
    <br/>
    2. <b>Retrieval:</b> Given a query, relevant documents are retrieved using similarity search
    <br/>
    3. <b>Generation:</b> The LLM generates a response conditioned on the retrieved context
    <br/><br/>
    This approach enables LLMs to provide more accurate, up-to-date, and verifiable
    responses while reducing hallucinations and extending their knowledge beyond
    training data.
    """
    story.append(Paragraph(intro_text, styles['BodyText']))
    story.append(PageBreak())

    # RAG Architecture
    arch_title = Paragraph("<b>2. RAG Architecture</b>", styles['Heading2'])
    story.append(arch_title)
    story.append(Spacer(1, 0.1*inch))

    arch_text = """
    <b>2.1 Core Components</b><br/><br/>

    <b>Document Processing:</b> Raw documents are preprocessed, chunked into
    manageable pieces, and converted into vector embeddings. Chunking strategies
    significantly impact retrieval quality and include fixed-size chunking,
    semantic chunking, and structure-aware chunking.
    <br/><br/>
    <b>Vector Database:</b> Embeddings are stored in specialized databases
    optimized for similarity search. Popular options include FAISS, Pinecone,
    Weaviate, and Chroma. These databases support approximate nearest neighbor
    (ANN) search for efficient retrieval at scale.
    <br/><br/>
    <b>Retriever:</b> Given a query, the retriever converts it to an embedding
    and searches the vector database for similar documents. Advanced retrievers
    use hybrid search combining dense and sparse retrieval, multi-vector approaches,
    or learned ranking models.
    <br/><br/>
    <b>Generator:</b> The LLM receives the query and retrieved context to generate
    a final response. Effective prompting techniques ensure the model properly
    utilizes the retrieved information while acknowledging limitations.
    <br/><br/>
    <b>2.2 Advanced Architectures</b><br/><br/>

    Recent research has introduced sophisticated RAG variants:
    <br/><br/>
    - <b>Self-RAG:</b> Models learn to retrieve selectively and critique their own outputs
    <br/>
    - <b>CRAG (Corrective RAG):</b> Evaluates and corrects retrieved documents before generation
    <br/>
    - <b>Multi-hop RAG:</b> Performs iterative retrieval for complex reasoning tasks
    <br/>
    - <b>Agentic RAG:</b> Uses LLM agents to orchestrate retrieval strategies
    <br/>
    - <b>Graph RAG:</b> Combines knowledge graphs with vector retrieval
    <br/><br/>

    These advanced approaches address limitations of naive RAG, such as poor
    retrieval quality, context length constraints, and complex reasoning requirements.
    """
    story.append(Paragraph(arch_text, styles['BodyText']))
    story.append(PageBreak())

    # Conclusion
    conclusion_title = Paragraph("<b>3. Conclusion and Future Directions</b>", styles['Heading2'])
    story.append(conclusion_title)
    story.append(Spacer(1, 0.1*inch))

    conclusion_text = """
    Retrieval-Augmented Generation represents a fundamental shift in how we build
    AI systems that require access to knowledge. By combining the reasoning
    capabilities of LLMs with the factual grounding of retrieved information,
    RAG enables more reliable, verifiable, and up-to-date AI applications.
    <br/><br/>
    Key future research directions include:
    <br/><br/>
    - Improved retrieval quality through better embedding models and hybrid search
    <br/>
    - Efficient handling of long contexts and large knowledge bases
    <br/>
    - Multi-modal RAG supporting text, images, tables, and other modalities
    <br/>
    - Better evaluation metrics and benchmarks for RAG systems
    <br/>
    - Integration with knowledge graphs and structured data
    <br/>
    - Privacy-preserving and secure RAG for sensitive information
    <br/><br/>
    As LLMs continue to evolve and improve, RAG will remain a critical technique
    for building practical, production-ready AI applications that users can trust.
    """
    story.append(Paragraph(conclusion_text, styles['BodyText']))

    # Build PDF
    doc.build(story)
    print(f"Created: {filename}")

# Create all PDFs
if __name__ == "__main__":
    print("Creating sample PDF files...")
    create_technical_doc()
    create_document_with_table()
    create_research_paper()
    print("Done! All sample PDFs created successfully.")
