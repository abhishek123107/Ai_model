# PDF + Image RAG System

LangChain + Pydantic based system for answering questions from PDFs with relevant images using advanced document processing.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up OpenAI API key in `.env` file:
```
OPENAI_API_KEY=your_key_here
```

3. Place your PDF in `data/` folder

## Frontend UI (Streamlit)

### Web Interface Features
- **📄 PDF Upload**: Drag & drop PDF files
- **💬 Chat Interface**: Natural language Q&A
- **🖼️ Image Display**: Automatic image rendering
- **📊 Processing Stats**: Real-time feedback
- **🎯 Confidence Scores**: AI response reliability
- **📚 Source Tracking**: Document chunk references

### UI Components
- **Sidebar**: Document upload and processing
- **Main Chat**: Interactive Q&A with history
- **Metrics Display**: Confidence and source counts
- **Image Gallery**: Extracted images preview
- **Responsive Design**: Works on all devices

## Usage

### Web Interface (Recommended)
```bash
python run_streamlit.py
```
Or directly:
```bash
streamlit run app.py
```

### Command Line Interface
```bash
python main.py
```

### Standalone Components
```bash
python document_processor.py
python vector_store.py
```

## Document Processing Pipeline

### PyMuPDF (fitz)
- High-quality PDF image extraction
- Preserves image resolution and metadata
- Extracts images from each page with positioning info

### Unstructured
- Complex document partitioning
- Table detection and extraction
- Structured content analysis (text, tables, images)
- High-resolution processing strategy

### Pillow (PIL)
- Image processing and optimization
- Resizing for web/API usage
- Quality optimization and compression
- Format conversion

## Vector Database (ChromaDB)

### ChromaDB Features
- **Free & Open-Source**: No licensing costs
- **Persistent Storage**: Data saved to disk automatically
- **Multi-modal**: Stores both text and image descriptions
- **Metadata Support**: Rich filtering and categorization
- **LangChain Integration**: Seamless retrieval chain integration

### Vector Store Capabilities
- **Text Documents**: PDF chunks with embeddings
- **Image Descriptions**: Searchable image metadata
- **Scope Rules**: AI behavior guidelines stored as vectors
- **Type-based Search**: Filter by content type (text, image, scope_rule)
- **Semantic Search**: Find relevant content by meaning

### Storage Structure
```
chroma_db/
├── document_scope/
│   ├── text_chunks (PDF content)
│   ├── image_descriptions (image metadata)
│   └── scope_rules (AI guidelines)
```

## Architecture

- **LangChain**: PDF processing, text chunking, retrieval chain
- **Pydantic**: Structured output validation (AnswerWithImage model)
- **ChromaDB**: Vector database for semantic search and scope storage
- **OpenAI**: Embeddings and LLM for question answering
- **DocumentProcessor**: Complete PDF + image extraction pipeline
- **VectorStore**: Manages ChromaDB operations and scope rules

## Output Format

Each query returns structured response:
- `answer`: Main text response
- `image_path`: Path to relevant image
- `confidence`: Confidence score (0-1)
- `sources`: Source document chunks used

## Processing Features

- Automatic image extraction from PDF pages
- Structured content partitioning
- Image optimization and resizing
- Table detection and extraction
- Metadata preservation
- Base64 encoding for API usage
