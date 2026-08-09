# 📰 AjitNews AI

**AjitNews AI** is an AI-powered News Research Assistant that allows users to input multiple news article URLs and ask questions in natural language. The application uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information from the articles and generate accurate, context-aware answers using a Large Language Model (LLM).

---

## 🚀 Features

- Process multiple news article URLs.
- Extract and preprocess article content automatically.
- Generate semantic embeddings for efficient document retrieval.
- Store embeddings in a FAISS vector database.
- Ask natural language questions related to the uploaded articles.
- Generate context-aware answers based only on the retrieved article content.
- Simple and interactive Streamlit user interface.

---

## 🛠️ Tech Stack

| Component | Technology |
|----------|------------|
| Language | Python |
| UI Framework | Streamlit |
| LLM Framework | LangChain |
| LLM | OpenAI GPT |
| Embeddings | OpenAI Embeddings |
| Vector Database | FAISS |
| Document Loader | UnstructuredURLLoader |
| Environment | python-dotenv |

---

## ⚙️ How It Works

1. Enter one or more news article URLs.
2. Click **Process URLs**.
3. The application:
   - Loads article content.
   - Splits text into smaller chunks.
   - Generates embeddings using OpenAI Embeddings.
   - Stores the embeddings in a FAISS vector database.
4. Enter your question.
5. The application retrieves the most relevant document chunks using semantic search.
6. The retrieved context is passed to the OpenAI LLM.
7. The model generates an answer based on the retrieved information.

---

## 📦 Installation

```bash
# Clone the repository
git clone https://github.com/your-username/ajitnews-ai.git

cd ajitnews-ai

# Create virtual environment
python -m venv .venv

# Activate virtual environment

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

---

## 🔑 Environment Setup

Create a `.env` file in the project root.

```env
OPENAI_API_KEY=your_openai_api_key
```

---

## ▶️ Run the Application

```bash
streamlit run main.py
```

Open the local URL displayed in the terminal (typically **http://localhost:8501**).

---

## 📁 Project Structure

```text
ajitnews-ai/
│
├── main.py
├── requirements.txt
├── .env
├── faiss_store_openai.pkl
├── README.md
└── assets/
    └── ui-screenshot.png
```

---

## 🧠 Core Concepts

- Retrieval-Augmented Generation (RAG)
- Large Language Models (LLMs)
- Semantic Search
- OpenAI Embeddings
- Vector Database (FAISS)
- Document Chunking
- Similarity Search
- Context-Aware Question Answering

---

## 📌 Applications

- News Research
- Document Question Answering
- Knowledge Retrieval
- Research Assistance
- Enterprise Document Search

---

## 👨‍💻 Author

**Ajit Pal**

B.Tech in Electronics & Communication Engineering

Interested in Artificial Intelligence, Machine Learning, Data Analytics, and Software Development.

---

## 📄 License

This project is intended for educational and learning purposes.
