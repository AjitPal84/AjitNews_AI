import os
import streamlit as st
from dotenv import load_dotenv

st.set_page_config(page_title="AjitNews AI", page_icon="🎓")
# --- Modern & Free LangChain Imports ---
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import UnstructuredURLLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS

# --- Standard LangChain Chains & Prompts ---
from langchain_classic.chains import create_retrieval_chain  # type: ignore
from langchain_classic.chains.combine_documents import create_stuff_documents_chain  # type: ignore
from langchain_core.prompts import ChatPromptTemplate

# Load environment variables (.env file with GOOGLE_API_KEY)
load_dotenv()

st.title("AjitNews AI:News Research Tool🕵️")
st.sidebar.title("News Article URLs")

# Collect URLs from sidebar
urls = []
for i in range(3):
    url = st.sidebar.text_input(f"URL {i+1}")
    urls.append(url)

st.sidebar.markdown("---")
answer_style = st.sidebar.radio(
    "Answer Style",
    ["Quick Summary", "Detailed Analysis"],
    index=0
)
tone = st.sidebar.selectbox(
    "Tone",
    ["Formal", "Casual", "Bullet-Point"]
)

process_url_clicked = st.sidebar.button("Process URLs")
folder_path = "faiss_store"

main_placeholder = st.empty()

# Cache heavy model loaders so Streamlit doesn't reload them on every click
@st.cache_resource
def load_models():
    # Free Gemini LLM model
    llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0.1)
    # Free local embeddings (runs on CPU)
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    return llm, embeddings

llm, embeddings = load_models()

if process_url_clicked:
    # 1. Filter out empty URLs
    valid_urls = [u.strip() for u in urls if u.strip()]
    
    if not valid_urls:
        st.sidebar.error("Please enter at least one valid URL!")
    else:
        try:
            # Load data with standard Browser headers to avoid 403 Forbidden errors
            main_placeholder.text("Data Loading...Started...✅✅✅")
            headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
            loader = UnstructuredURLLoader(urls=valid_urls, headers=headers)
            data = loader.load()
            
            # Split data
            main_placeholder.text("Text Splitter...Started...✅✅✅")
            text_splitter = RecursiveCharacterTextSplitter(
                separators=['\n\n', '\n', '.', ','],
                chunk_size=1000
            )
            docs = text_splitter.split_documents(data)
            
            # Create embeddings and build FAISS index locally
            main_placeholder.text("Embedding Vector Started Building...✅✅✅")
            vectorstore_local = FAISS.from_documents(docs, embeddings)

            # Save FAISS index
            vectorstore_local.save_local(folder_path)
                
            main_placeholder.text("Processing Complete! You can now ask questions below. 🎉")
        except Exception as e:
            st.error(f"An error occurred while processing the URLs: {e}")

# Render input box on main page
query = st.text_input("Question: ")

if query:
    if os.path.exists(folder_path):
        # Load FAISS vector store natively
        vectorstore = FAISS.load_local(
            folder_path, 
            embeddings, 
            allow_dangerous_deserialization=True
        )
        
        # Define system prompt
        # Build system prompt dynamically based on user's tone/depth choice
        depth_instruction = (
            "Keep the full answer short — 2-3 sentences max."
            if answer_style == "Quick Summary"
            else "Give a detailed, well-structured answer covering all relevant points from the context."
        )

        tone_instruction = {
            "Formal": "Write in a professional, formal tone.",
            "Casual": "Write in a casual, conversational tone, like explaining to a friend.",
            "Bullet-Point": "Structure the answer as clear bullet points instead of paragraphs."
        }[tone]

        system_prompt = (
            "You are an assistant that answers questions STRICTLY using the provided context below, "
            "which was extracted directly from news article webpages. "
            "Do NOT use any outside knowledge, assumptions, or information you were trained on. "
            "Only use facts, figures, names, and details that are explicitly present in the context. "
            "If the context does not contain enough information to answer the question, "
            "respond exactly with: 'The provided articles do not contain enough information to answer this.' "
            "Do not guess or fill gaps with general knowledge.\n\n"
            "ALWAYS start your response with a single line formatted exactly as:\n"
            "<one sentence summary of the answer>\n\n"
            "Then, on a new line, give the full answer using only the context.\n"
            f"{depth_instruction}\n"
            f"{tone_instruction}\n\n"
            "Context: {context}"
        
        )
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("human", "{input}"),
        ])
        
        # Create LCEL Retrieval Chain
        question_answer_chain = create_stuff_documents_chain(llm, prompt)
        chain = create_retrieval_chain(vectorstore.as_retriever(), question_answer_chain)
        
        # Run the query
        result = chain.invoke({"input": query})
        
        st.header("Answer")
        st.write(result.get("answer", ""))

        # Display sources
        docs = result.get("context", [])
        sources = set([doc.metadata.get("source") for doc in docs if doc.metadata.get("source")])
        
        if sources:
            st.subheader("Sources:")
            for source in sources:
                st.write(source)
    else:
        st.warning("Please process article URLs first before asking a question.")