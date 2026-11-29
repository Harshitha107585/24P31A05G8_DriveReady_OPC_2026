# Day 5 – PDF Question Answering with RAG

## Objective
Build a Retrieval-Augmented Generation (RAG) application that extracts text from a PDF, splits it into chunks, converts the chunks into embeddings, stores them in FAISS, retrieves relevant context, and asks a Groq model to answer questions using that context.

## Concepts covered
- PDF text extraction with PyMuPDF
- OCR fallback with Tesseract and pytesseract
- Text chunking with overlap
- Sentence Transformers embeddings
- FAISS similarity search
- Groq chat completion for grounded answers

## Requirements
- Python 3.9+
- Groq API key
- Tesseract OCR installed on your computer for scanned/image-only PDF pages

Install Python dependencies:

```bash
pip install pymupdf sentence-transformers faiss-cpu groq numpy pillow pytesseract
```

Install Tesseract OCR separately:
- Windows: install the Tesseract OCR application and ensure `tesseract.exe` is on PATH.
- Ubuntu/Debian: `sudo apt-get install tesseract-ocr`
- macOS: `brew install tesseract`

Set the Groq key:

**Windows PowerShell**
```powershell
$env:GROQ_API_KEY="your_groq_api_key"
```

**macOS / Linux**
```bash
export GROQ_API_KEY="your_groq_api_key"
```

## Run

```bash
python task.py path/to/your-document.pdf
```

To retrieve a different number of relevant chunks:

```bash
python task.py path/to/your-document.pdf --top-k 5
```

The first run may download the embedding model. Ask questions in the terminal and type `exit` to stop.

## How it works
1. Extract text from the PDF; use OCR when a page has no selectable text.
2. Split the text into overlapping chunks.
3. Encode chunks with `all-MiniLM-L6-v2`.
4. Store normalized vectors in a FAISS index.
5. Encode each question and retrieve the most similar chunks.
6. Send the retrieved context and question to Groq. The assistant is instructed not to answer from outside the PDF.

## Files
- `task.py` – complete PDF RAG pipeline and interactive question-answering loop.
- `README.md` – installation, configuration, and usage instructions.
