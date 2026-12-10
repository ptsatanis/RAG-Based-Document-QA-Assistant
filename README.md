# RAG-Based-Document-QA-Assistant
An interactive RAG-based PDF Question Answering Assistant using LangChain, Hugging Face Sentence Transformers, ChromaDB, Google Gemini, and Gradio.

📄 RAG-Based Document QA Assistant

An interactive Retrieval-Augmented Generation (RAG) application that enables users to upload PDF documents and ask questions using natural language. The system retrieves relevant information from uploaded documents and leverages Google Gemini to generate context-aware answers with source citations.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python" alt="Python"/>
  <img src="https://img.shields.io/badge/LangChain-Framework-green" alt="LangChain"/>
  <img src="https://img.shields.io/badge/ChromaDB-Vector%20Database-orange" alt="ChromaDB"/>
  <img src="https://img.shields.io/badge/Google-Gemini-4285F4?logo=google" alt="Google Gemini"/>
  <img src="https://img.shields.io/badge/Gradio-Interface-FF7C00?logo=gradio" alt="Gradio"/>
</p>
🚀 Overview

This project implements a complete RAG pipeline that combines semantic search with Large Language Models (LLMs) to provide accurate, document-grounded answers.

Instead of relying solely on the LLM's pretrained knowledge, the application retrieves relevant passages from uploaded PDFs and uses them as context when generating responses.

The application also maintains conversational history, allowing users to ask follow-up questions while preserving context.
✨ Features

    📂 PDF Upload: Upload and process PDF documents for question answering.
    🔍 Semantic Search: Retrieve relevant document passages using vector similarity.
    🧩 Text Chunking: Split documents into smaller, overlapping chunks for efficient retrieval.
    🤗 Hugging Face Embeddings: Generate semantic embeddings using Sentence Transformers.
    🗄️ Persistent Vector Storage: Store document embeddings using ChromaDB.
    🤖 Google Gemini Integration: Generate context-grounded responses using an LLM.
    💬 Conversational Memory: Maintain conversation history for contextual follow-up questions.
    📑 Source Citations: Display retrieved sources with page references.
    ⚙️ Configurable Retrieval: Adjust retrieval parameters to control the number of relevant chunks.
    🗂️ Document Management: Index, list, and delete stored documents.
    🖥️ Interactive UI: User-friendly interface built with Gradio.

🏗️ System Architecture

The application follows a Retrieval-Augmented Generation workflow:


    flowchart TD

    A[PDF Documents] --> B[Text Extraction]
    B --> C[Text Chunking]
    C --> D[Embedding Generation]
    D --> E[(ChromaDB Vector Store)]

    F[User Question] --> G[Query Embedding]
    G --> H[Semantic Retrieval]
    E --> H

    H --> I[Relevant Document Chunks]
    I --> J[Context + Conversation History]
    K[User Question] --> J
    J --> L[Google Gemini LLM]
    L --> M[Generated Answer]
    M --> N[Source Citations & Page References]


🔄 RAG Pipeline

    Document Ingestion: Users upload PDF documents through the Gradio interface.
    Text Extraction: Extract textual content from uploaded PDFs.
    Text Chunking: Divide extracted text into smaller, overlapping chunks.
    Embedding Generation: Convert chunks into semantic vector representations using Hugging Face Sentence Transformers.
    Vector Storage: Store embeddings and document metadata in ChromaDB.
    Query Processing: Convert the user's question into an embedding.
    Semantic Retrieval: Retrieve the most relevant document chunks using similarity search.
    Answer Generation: Send retrieved context, the question, and conversational history to Google Gemini.
    Response Generation: Display the generated answer alongside source citations and page references.🔄 RAG Pipeline

    Document Ingestion: Users upload PDF documents through the Gradio interface.
    Text Extraction: Extract textual content from uploaded PDFs.
    Text Chunking: Divide extracted text into smaller, overlapping chunks.
    Embedding Generation: Convert chunks into semantic vector representations using Hugging Face Sentence Transformers.
    Vector Storage: Store embeddings and document metadata in ChromaDB.
    Query Processing: Convert the user's question into an embedding.
    Semantic Retrieval: Retrieve the most relevant document chunks using similarity search.
    Answer Generation: Send retrieved context, the question, and conversational history to Google Gemini.
    Response Generation: Display the generated answer alongside source citations and page references.


⚙️ Installation & Setup
1. Clone the Repository

       git clone https://github.com/YOUR_USERNAME/RAG-Based-Document-QA-Assistant.git

        cd RAG-Based-Document-QA-Assistant

2. Create a Virtual Environment

       python -m venv venv

Activate the environment:

Windows:

    venv\Scripts\activate

Linux / macOS:

    source venv/bin/activate

3. Install Dependencies

       pip install -r requirements.txt

4. Configure API Key

Create a .env file in the root directory:

    GOOGLE_API_KEY=your_google_gemini_api_key

Obtain your API key from Google AI Studio.

5. Run the Application

        python gradio_app.py

Open the local Gradio URL displayed in your terminal to access the application.


💻 How to Use

    Launch the application.
    Upload your PDF document(s).
    Index the documents to extract text, generate embeddings, and store them in ChromaDB.
    Enter a question related to your documents.
    Configure retrieval parameters if needed.
    Submit your question and receive an AI-generated answer.
    Review the source citations and page references.
    Ask follow-up questions using the conversational history.
    Manage your indexed documents by listing or deleting them.


📸 Application Screenshots

Screenshots of the application will be added here.

<!-- Replace the placeholders below with actual screenshots -->

<p align="center">
  <img src="screenshots/chatbot.png" width="800" alt="Main Interface"/>
</p>

<p align="center">
  <img src="screenshots/chatbot2.png" width="800" alt="Question Answering Example"/>
</p>

<p align="center">
  <img src="screenshots/doc_upload2.png" width="800" alt="Upload Documents"/>
</p>

<p align="center">
  <img src="screenshots/doc_manager.png" width="800" alt="View and Delete Documents"/>
</p>

<p align="center">
  <img src="screenshots/settings" width="800" alt="Edit Model's Temperature and Number of Chunks"/>
</p>


🧠 Key Concepts Demonstrated

    Retrieval-Augmented Generation (RAG)
    Semantic Search and Vector Similarity
    Text Embeddings and Sentence Transformers
    Document Processing and Chunking
    Vector Database Integration
    Large Language Model Integration
    Conversational Question Answering
    Context-Aware Prompt Engineering
    Persistent Data Storage
    Interactive AI Application Development

🔮 Future Improvements

    Support for additional document formats such as DOCX and TXT.
    Hybrid search combining keyword-based and semantic retrieval.
    Reranking mechanisms to improve retrieval relevance.
    Streaming responses for improved user experience.
    Multi-user support and document access control.
    Docker containerization and cloud deployment.
