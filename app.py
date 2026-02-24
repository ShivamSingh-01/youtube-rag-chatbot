import streamlit as st
from transcript import get_transcript, extract_video_id
from rag_pipeline import RAGPipeline
import os
from dotenv import load_dotenv
load_dotenv()
st.set_page_config(
    page_title="YouTube Video RAG Chatbot",
    page_icon="🎬",
    layout="wide"
)
st.title("🎬 YouTube Video RAG Chatbot")
st.markdown("Ask questions about any YouTube video without watching it!")
if 'rag_pipeline' not in st.session_state:
    st.session_state.rag_pipeline = None
if 'video_id' not in st.session_state:
    st.session_state.video_id = None
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
with st.sidebar:
    st.header("📹 Video Input")
    video_url = st.text_input("Paste YouTube URL:", placeholder="https://youtube.com/watch?v=...")
    
    if st.button("Process Video", type="primary"):
        if video_url:
            try:
                with st.spinner("Fetching transcript..."):
                    transcript = get_transcript(video_url)
                
                with st.spinner("Creating embeddings..."):
                    st.session_state.rag_pipeline = RAGPipeline()
                    chunk_count = st.session_state.rag_pipeline.create_vectorstore(transcript)
                    st.session_state.video_id = extract_video_id(video_url)
                    st.session_state.chat_history = []
                
                st.success(f"✅ Video processed! Created {chunk_count} chunks.")
            except Exception as e:
                st.error(f"Error: {str(e)}")
        else:
            st.warning("Please enter a YouTube URL")
    
    st.divider()
    st.markdown("### 💡 Tips")
    st.markdown("- Paste a YouTube link and click Process")
    st.markdown("- Ask questions about the video content")
    st.markdown("- The AI will answer based on the transcript")
    
    st.divider()
    st.markdown("### 🔧 Model")
    model_name = os.getenv("OLLAMA_MODEL", "llama2")
    st.info(f"Using: **{model_name}** (Free Ollama LLM)")
if st.session_state.rag_pipeline:
    st.markdown("---")
    st.subheader("💬 Ask Questions")
    
    question = st.chat_input("What would you like to know about this video?")
    
    if question:
        with st.spinner("Thinking..."):
            try:
                answer, sources = st.session_state.rag_pipeline.ask_question(question)
                st.session_state.chat_history.append({
                    "question": question,
                    "answer": answer,
                    "sources": sources
                })
            except Exception as e:
                st.error(f"Error: {str(e)}")
    
    for chat in st.session_state.chat_history:
        with st.chat_message("user"):
            st.write(chat["question"])
        with st.chat_message("assistant"):
            st.write(chat["answer"])
            with st.expander("📄 Source Context"):
                for i, doc in enumerate(chat["sources"]):
                    st.markdown(f"**Chunk {i+1}:** {doc.page_content[:300]}...")
else:
    st.info("👈 Enter a YouTube video URL in the sidebar to get started!")
    
    st.markdown("### How it works")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("**1. Paste Link**")
        st.markdown("Enter any YouTube video URL")
    with col2:
        st.markdown("**2. Process Video**")
        st.markdown("Transcript is extracted and indexed")
    with col3:
        st.markdown("**3. Ask Questions**")
        st.markdown("Get instant answers from the video")