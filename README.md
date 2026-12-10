# RAG-Based-Document-QA-Assistant
An interactive RAG-based PDF Question Answering Assistant using LangChain, Hugging Face Sentence Transformers, ChromaDB, Google Gemini, and Gradio.

📄 RAG-Based Document QA Assistant

An interactive Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents and ask questions in natural language. The application retrieves relevant information from uploaded documents and uses Google's Gemini LLM to generate accurate, context-aware responses with source citations.

🚀 Features
PDF Document Upload: Upload PDF files and process their contents for question answering.
Document Processing: Extract text, split documents into manageable chunks, and generate semantic embeddings.
Semantic Search: Retrieve relevant document passages using similarity search.
Persistent Vector Storage: Store and manage document embeddings using ChromaDB.
LLM-Powered Responses: Generate context-grounded answers using Google Gemini.
Conversational History: Maintain conversation context for follow-up questions.
Source Citations: Display references to retrieved document passages, including page numbers.
Configurable Retrieval: Customize retrieval parameters to control the number of relevant document chunks.
Document Management: Index, list, and delete uploaded documents.
Interactive Interface: User-friendly Gradio interface for document interaction and question answering.
🛠️ Tech Stack
Technology	Purpose
Python	Core programming language
LangChain	RAG pipeline and document processing
Hugging Face Sentence Transformers	Semantic embedding generation
ChromaDB	Persistent vector database
Google Gemini	Large Language Model for answer generation
Gradio	Interactive web interface
PyPDF	PDF text extraction
🏗️ System Architecture

The application follows a Retrieval-Augmented Generation pipeline:

Document Upload: Users upload PDF documents through the Gradio interface.
Text Extraction: Extract textual content from the uploaded PDFs.
Text Chunking: Split extracted text into smaller, overlapping chunks.
Embedding Generation: Convert text chunks into vector embeddings using Hugging Face Sentence Transformers.
Vector Storage: Store embeddings and associated metadata in ChromaDB.
Query Processing: Convert the user's natural language question into an embedding.
Semantic Retrieval: Retrieve the most relevant document chunks based on vector similarity.
Answer Generation: Pass the retrieved context, user question, and conversational history to Google Gemini.
Response & Citations: Display the generated answer along with source references and page numbers.
RAG Workflow
text
          PDF Documents
                |
                v
         Text Extraction
                |
                v
          Text Chunking
                |
                v
       Embedding Generation
                |
                v
          ChromaDB
        (Vector Storage)
                |
                |
User Question ---+
       |
       v
Query Embedding
       |
       v
Semantic Retrieval
       |
       v
Relevant Document Chunks
       |
       v
 Google Gemini LLM
       |
       v
 Context-Grounded Answer
       |
       v
   Source Citations

📦 Installation
1. Clone the Repository
bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY

2. Create a Virtual Environment
bash
python -m venv venv


Activate the environment:

Windows:

bash
venv\Scripts\activate


Linux / macOS:

bash
source venv/bin/activate

3. Install Dependencies
bash
pip install -r requirements.txt

4. Configure Environment Variables

Create a .env file in the project root directory:

env
GOOGLE_API_KEY=your_google_gemini_api_key


Replace the placeholder with your actual Google Gemini API key.

Important: Never commit your API keys or .env file to GitHub. Add .env to your .gitignore file.

▶️ Usage

Start the application:

bash
python app.py


Open the local Gradio URL displayed in your terminal.

Using the Application
Upload one or more PDF documents.
Index the uploaded documents to generate embeddings and store them in ChromaDB.
Enter a natural language question about the uploaded documents.
Adjust retrieval parameters if needed.
Submit your question and receive a context-grounded response.
Review the source citations and page references to verify the answer.
Manage your indexed documents by listing or deleting them.
📁 Project Structure
text
RAG-Based-Document-QA-Assistant/
│
├── app.py                  # Gradio application entry point
├── requirements.txt        # Project dependencies
├── .env                    # Environment variables (not committed)
├── .gitignore              # Git ignored files
│
├── data/                   # Uploaded PDF documents
│
├── chroma_db/              # Persistent ChromaDB storage
│
├── src/                    # Core application modules
│   ├── document_processor.py
│   ├── embeddings.py
│   ├── vector_store.py
│   └── rag_pipeline.py
│
└── README.md


Note: Adjust the project structure above to match your actual repository.

🔑 API Configuration

This project uses the Google Gemini API for LLM-powered response generation.

You can obtain an API key from:

Google AI Studio

Make sure the API key is configured in your environment before launching the application.

💡 Key Concepts Demonstrated
Retrieval-Augmented Generation (RAG)
Semantic Search and Vector Similarity
Text Embeddings
Document Chunking and Preprocessing
Vector Database Integration
Large Language Model (LLM) Integration
Conversational Question Answering
Prompt Engineering and Context Management
Interactive Application Development
🔮 Future Improvements
Support for additional document formats (DOCX, TXT, etc.).
Hybrid search combining keyword-based and semantic retrieval.
Reranking retrieved passages to improve answer relevance.
Streaming responses for a better user experience.
Multi-user document management and authentication.
Deployment using Docker and cloud hosting.
👨‍💻 Author

Your Name

GitHub: @YOUR_USERNAME
LinkedIn: Your LinkedIn Profile

⭐ If you find this project interesting, consider giving the repository a star!
