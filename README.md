# 📰 AjitNews AI

**AjitNews AI** is an AI-powered News Research Assistant that allows users to analyze multiple news articles by simply providing their URLs and asking questions in natural language. Built using **Retrieval-Augmented Generation (RAG)**, the application retrieves relevant information from the articles and generates accurate, context-aware responses using Google's Gemini Large Language Model.

Instead of manually reading lengthy news articles, users can quickly obtain summaries, insights, and answers grounded in the uploaded content.

---

## 🖼️ UI Preview

<!-- Replace the line below with your actual screenshot -->
<!-- Example: ![AjitNews AI UI](assets/ui-screenshot.png) -->

> Add your application screenshot inside the `assets/` folder and update the image path above.

---

## ✨ Features

- 🔗 Process up to **3 news article URLs** simultaneously.
- 🤖 Ask questions in **natural language**.
- ⚡ AI-generated answers powered by **Google Gemini**.
- 📌 Automatic **TL;DR summary** before every detailed response.
- 🎯 Choose between **Quick Summary** and **Detailed Analysis**.
- 🎨 Select response tone:
  - Formal
  - Casual
  - Bullet Points
- 🔍 Displays **source URLs** for answer verification.
- 📚 Context-aware answers using **Retrieval-Augmented Generation (RAG)**.
- 🚀 Fast semantic search with **FAISS Vector Database**.

---

## 🛠️ Tech Stack

| Component | Technology |
|----------|------------|
| Programming Language | Python |
| UI Framework | Streamlit |
| LLM | Google Gemini |
| LLM Integration | LangChain |
| Embedding Model | HuggingFace `all-MiniLM-L6-v2` |
| Vector Database | FAISS |
| Document Loader | UnstructuredURLLoader |
| Environment Variables | python-dotenv |

---

## ⚙️ How It Works

1. Paste up to **3 news article URLs** into the sidebar.
2. Click **Process URLs**.
3. The application:
   - Extracts article content.
   - Splits text into smaller chunks.
   - Converts chunks into vector embeddings.
   - Stores embeddings inside a FAISS vector database.
4. Enter a question related to the uploaded articles.
5. The application retrieves the most relevant content using semantic similarity search.
6. Google Gemini generates an answer strictly based on the retrieved context.
7. The final output includes:
   - TL;DR Summary
   - Detailed Answer
   - Source References

---

## 🏗️ Architecture

```text
News Article URLs
        │
        ▼
UnstructuredURLLoader
        │
        ▼
Text Chunking
        │
        ▼
HuggingFace Embeddings
        │
        ▼
FAISS Vector Database
        │
        ▼
Similarity Search
        │
        ▼
Relevant Context
        │
        ▼
Google Gemini (LLM)
        │
        ▼
Generated Answer + Sources
```

---

## 📦 Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/ajitnews-ai.git

cd ajitnews-ai
```

### Create Virtual Environment

#### Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

#### Linux / macOS

```bash
python3 -m venv .venv

source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Setup

Create a `.env` file inside the project root.

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

You can obtain a free API key from **Google AI Studio**.

---

## ▶️ Run the Application

```bash
streamlit run main.py
```

The application will be available at:

```
http://localhost:8501
```

---

## 📂 Project Structure

```text
ajitnews-ai/
│
├── .streamlit/
│   └── config.toml
│
├── assets/
│   └── ui-screenshot.png
│
├── main.py
├── requirements.txt
├── .env
├── README.md
└── faiss_index/
```

---

## 🧠 Core Concepts

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Large Language Models (LLMs)
- Vector Embeddings
- FAISS Vector Database
- Prompt Engineering
- Document Chunking
- Context-Aware Question Answering

---

## 🎯 Applications

- News Research
- AI Research Assistant
- Knowledge Base Search
- Enterprise Document Search
- Financial News Analysis
- Market Intelligence
- Educational Research
- Content Summarization

---

## 🚀 Future Improvements

- PDF and DOCX document support
- Chat history and conversation memory
- Multi-language support
- Voice-based queries
- Support for multiple LLMs (OpenAI, Claude, Llama)
- Cloud vector databases (Pinecone, ChromaDB, Weaviate)
- Docker deployment
- User authentication

---

## 👨‍💻 Author

**Ajit Pal**

B.Tech in Electronics & Communication Engineering

Passionate about Artificial Intelligence, Generative AI, Data Analytics, Machine Learning, and Software Development.

---

## 📄 License

This project is licensed under the **MIT License**.

Feel free to fork, modify, and use it for learning or personal projects.
