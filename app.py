import os
import faiss
import pickle
import numpy as np
import streamlit as st
import re
from typing import List, Tuple, Dict
from PyPDF2 import PdfReader
from docx import Document
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
import google.generativeai as genai
import time

# ========================
# Configuration
# ========================
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

from sentence_transformers import SentenceTransformer
import torch

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
# Use a more powerful model for better embeddings
model = SentenceTransformer("all-mpnet-base-v2")
model._target_device = device

FAISS_INDEX_PATH = "faiss_index"
EMBEDDINGS_STORE = "embeddings.pkl"
CHUNK_SIZE = 5  # Number of sentences per chunk for better context
CHUNK_OVERLAP = 2  # Overlap between chunks for context continuity
TOP_K_MATCHES = 10  # Retrieve more matches for better context

# ========================
# File Extraction
# ========================
def extract_text_from_file(uploaded_file) -> str:
    text = ""
    if uploaded_file.type == "application/pdf":
        reader = PdfReader(uploaded_file)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:  # Some PDF pages might return None
                text += page_text + "\n"
    elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        doc = Document(uploaded_file)
        for para in doc.paragraphs:
            if para.text.strip():  # Skip empty paragraphs
                text += para.text + "\n"
    elif uploaded_file.type == "text/plain":
        text = uploaded_file.read().decode("utf-8")
    return text.strip()

# ========================
# Text Chunking
# ========================
def create_text_chunks(text: str) -> List[str]:
    """Split text into overlapping chunks for better context preservation"""
    # First split into sentences
    sentences = re.split(r'(?<=[.!?])\s+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    # Create overlapping chunks
    chunks = []
    for i in range(0, len(sentences), CHUNK_SIZE - CHUNK_OVERLAP):
        chunk_end = min(i + CHUNK_SIZE, len(sentences))
        if chunk_end - i < 2:  # Skip very small chunks
            continue
        chunk = " ".join(sentences[i:chunk_end])
        chunks.append(chunk)
    
    return chunks

# ========================
# Embedding Storage
# ========================
def store_embeddings(text: str, doc_name: str):
    """Store document chunks and their embeddings"""
    # Create meaningful chunks
    chunks = create_text_chunks(text)
    
    # Generate embeddings
    embeddings = model.encode(chunks, convert_to_numpy=True)
    
    # Create and store FAISS index
    os.makedirs(FAISS_INDEX_PATH, exist_ok=True)
    index_path = os.path.join(FAISS_INDEX_PATH, f"{doc_name}.faiss")
    
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)
    faiss.write_index(index, index_path)
    
    # Store chunks and embeddings for later retrieval
    with open(EMBEDDINGS_STORE, "ab") as f:
        pickle.dump({doc_name: {"embeddings": embeddings, "chunks": chunks}}, f)
    
    return index_path

# ========================
# Relevance Scoring
# ========================
def score_relevance(query_embedding, doc_embeddings):
    """Calculate relevance scores between query and document chunks"""
    # L2 distance to similarity score conversion
    similarities = []
    for embedding in doc_embeddings:
        # Convert to 1D arrays
        q_emb = query_embedding.reshape(1, -1)
        d_emb = embedding.reshape(1, -1)
        # Calculate L2 distance
        l2_dist = np.linalg.norm(q_emb - d_emb)
        # Convert distance to similarity (higher is better)
        similarity = 1.0 / (1.0 + l2_dist)
        similarities.append(similarity)
    return similarities

# ========================
# FAISS Querying
# ========================
def query_faiss(query: str) -> List[Tuple[str, List[str]]]:
    """Query all documents and return most relevant chunks"""
    query_embedding = model.encode([query], convert_to_numpy=True)[0]  # Get single embedding
    results = []
    
    try:
        # Load all data from the pickle file into one dictionary
        all_data = {}
        with open(EMBEDDINGS_STORE, "rb") as f:
            while True:
                try:
                    entry = pickle.load(f)
                    all_data.update(entry)
                except EOFError:
                    break
        
        # Iterate over all FAISS index files
        for file in os.listdir(FAISS_INDEX_PATH):
            if not file.endswith(".faiss"):
                continue
            
            index_path = os.path.join(FAISS_INDEX_PATH, file)
            doc_name = file.replace(".faiss", "")
            
            # Skip if we don't have corresponding text
            if doc_name not in all_data:
                continue
            
            # Load the index
            index = faiss.read_index(index_path)
            D, I = index.search(query_embedding.reshape(1, -1), k=TOP_K_MATCHES)
            
            # Get corresponding chunks
            chunks = all_data[doc_name]["chunks"]
            
            # Check if any match is relevant (using a better threshold)
            if len(I[0]) > 0:
                valid_indices = [i for i in I[0] if 0 <= i < len(chunks)]
                if valid_indices:
                    matched_chunks = [chunks[i] for i in valid_indices]
                    results.append((doc_name, matched_chunks))
        
        # Sort results by most relevant document first
        if results:
            # Use the first match's distance as a proxy for document relevance
            results.sort(key=lambda x: D[0][0] if len(D) > 0 and len(D[0]) > 0 else float('inf'))
            
    except Exception as e:
        st.error(f"Error during document search: {str(e)}")
        return []
        
    return results

# ========================
# Gemini Response
# ========================
def get_gemini_response(query: str, matched_text: List[str]) -> str:
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        
        # Improved prompt with better instructions
        prompt = f"""
You are a helpful AI assistant that answers questions based only on the provided context.
If the answer is not in the context, say "I don't have enough information to answer this question based on the provided documents."
Do not make up information or use knowledge outside the context.

QUERY: {query}

CONTEXT:
{' '.join(matched_text)}

Please provide a specific answer with details from the context. If appropriate, cite specific parts of the documents.
"""
        
        response = model.generate_content(prompt)
        return response.text if response.text else "No response generated."
        
    except Exception as e:
        return f"Error generating response: {str(e)}"

# ========================
# Streamlit UI
# ========================
def main():
    st.set_page_config(page_title="Gen AI Research Assistant", layout="wide")
    st.title("Revolutionizing Business Use Cases with Generative AI for Research Journals")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    if "generated_outputs" not in st.session_state:
        st.session_state.generated_outputs = {}
    if "document_texts" not in st.session_state:
        st.session_state.document_texts = {}

    # Sidebar: Upload + Options
    st.sidebar.header("📂 Upload Documents")
    uploaded_files = st.sidebar.file_uploader(
        "Upload PDF, Word, or Text Files",
        type=["pdf", "docx", "txt"],
        accept_multiple_files=True
    )

    selected_mode = st.sidebar.radio("Choose an Option", ["Summary", "Business Insights", "Impact on Industries"])

    summary_format = []
    if selected_mode == "Summary":
        summary_format = st.sidebar.radio("Select Summary Type", ["Concise", "Detailed", "Bullet points", "Easy to understand"])

    generate = st.sidebar.button(f"Generate {selected_mode}")

    # File Processing
    if uploaded_files:
        for uploaded_file in uploaded_files:
            with st.spinner(f"Processing {uploaded_file.name}..."):
                text = extract_text_from_file(uploaded_file)
                if text:
                    st.session_state.document_texts[uploaded_file.name] = text
                    store_embeddings(text, uploaded_file.name)
        st.toast("Documents processed successfully!")

    # Display Output (Summary / Insight / Impact)
    if generate and uploaded_files:
        for uploaded_file in uploaded_files:
            doc_name = uploaded_file.name
            if doc_name not in st.session_state.document_texts:
                st.warning(f"No text found for document: {doc_name}")
                continue

            # Enhanced prompts for different modes
            query_map = {
                "Summary": f"""Provide a {', '.join(summary_format) if summary_format else 'concise'} summary of the document. 
                              Focus on the main points, key findings, and conclusions.""",
                "Business Insights": f"""Extract the business insights from this document that would help stakeholders make decisions. 
                                       Include potential applications, business impacts, and actionable recommendations.""",
                "Impact on Industries": f"""Analyze how the content of this document might impact different industries.
                                          Identify which sectors would be most affected and how they might adapt to the findings."""
            }

            st.subheader(f"{selected_mode} for `{doc_name}`")
            
            # Use the entire document text for document-wide operations like summarization
            prompt = f"""
Task: {query_map[selected_mode]}

Document Content:
{st.session_state.document_texts[doc_name][:8000]}  

Focus on providing a high-quality {selected_mode.lower()} based on the document content above.
"""
            
            response_text = get_gemini_response(query_map[selected_mode], [st.session_state.document_texts[doc_name][:8000]])
            
            # Display response
            response_container = st.empty()
            response_container.markdown(response_text)
            
            if response_text:
                st.session_state.generated_outputs[f"{selected_mode}_{doc_name}"] = response_text
            else:
                st.warning(f"⚠️ No relevant data found in `{doc_name}` for generating {selected_mode.lower()}.")

    # Center QnA Chat
    query = st.text_input("💬 Ask a question based on your documents:")
    
    if st.button("Get Answer"):
        if query:
            with st.spinner("Searching documents for relevant information..."):
                matched_results = query_faiss(query)
                
            if matched_results:
                # Display which document(s) contained matches
                doc_sources = [doc_name for doc_name, _ in matched_results]
                st.info(f"Found relevant information in: {', '.join(doc_sources)}")
                
                # Use top 3 chunks from the most relevant document for better context
                doc_name, matched_chunks = matched_results[0]
                context = matched_chunks[:3]  # Top 3 most relevant chunks
                
                st.subheader(f"Answer based on document: `{doc_name}`")
                
                with st.spinner("Generating answer..."):
                    response_text = get_gemini_response(query, context)
                    
                response_container = st.empty()
                response_container.markdown(response_text)
                st.session_state.chat_history.append((query, response_text))
            else:
                st.warning("⚠️ No relevant matches found in the uploaded documents.")
        else:
            st.info("ℹ️ Please enter a question.")

    # Chat History Sidebar
    with st.sidebar.expander("📜 Chat History", expanded=True):
        for i, (q, a) in enumerate(reversed(st.session_state.chat_history)):
            st.markdown(f"**Q{i+1}:** {q}")
            st.markdown(f"_A{i+1}:_ {a}")

if __name__ == "__main__":
    main()