
# AI-Powered Document Question Answering System

## Overview

The AI-Powered Document Question Answering System is a Python-based application that allows users to upload PDF documents and ask questions about their content.

The application extracts text from PDF files, preprocesses the extracted content, generates text embeddings, and uses semantic search to identify relevant information.

A Hugging Face question-answering model then generates answers based on the retrieved document context.

## Features

- Upload and process PDF documents.
- Extract text from PDF files.
- Preprocess and split text into smaller chunks.
- Generate semantic embeddings.
- Retrieve relevant document content using cosine similarity.
- Generate context-based answers using Hugging Face Transformers.
- Interactive web interface using Streamlit.

## Technologies Used

- Python
- Hugging Face Transformers
- PyTorch
- Sentence Transformers
- NLP
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- PyPDF2

## Project Structure

```text
AI-Powered-Document-QA-System/
│
├── data/
├── src/
│   ├── __init__.py
│   ├── pdf_reader.py
│   ├── text_processor.py
│   ├── embeddings.py
│   └── qa_system.py
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Powered-Document-QA-System.git
```

### 2. Open the project directory

```bash
cd AI-Powered-Document-QA-System
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

## How It Works

1. User uploads a PDF document.
2. PyPDF2 extracts the text.
3. Extracted text is divided into smaller chunks.
4. Sentence Transformers converts chunks into embeddings.
5. Semantic search retrieves relevant document sections.
6. Hugging Face generates an answer using the retrieved context.
7. The answer is displayed through the Streamlit interface.

## Future Improvements

- Support multiple PDF documents.
- Add conversation history.
- Implement FAISS vector database.
- Add source page references.
- Integrate large language models for more detailed responses.
- Deploy the application online.

## Author

Anurag Kumar Singh

Electronics and Communication Engineering

GitHub: https://github.com/anurag247200
