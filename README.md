# YouTube Video RAG Chatbot
An AI-powered system that allows users to paste a YouTube video link and interact with the video content through natural language questions using Retrieval-Augmented Generation (RAG).
## Features
- 🎬 Extract transcripts from any YouTube video
- 💬 Ask questions about video content
- 🔍 Semantic search using FAISS vector database
- 🤖 Free LLM using Ollama (no API costs)
- 📚 Source-based answers (reduces hallucinations)
## Tech Stack
- **Backend**: Python, LangChain
- **LLM**: Ollama (llama2) - Free & Open Source
- **Vector DB**: FAISS
- **Frontend**: Streamlit
- **Transcript**: youtube-transcript-api
## Prerequisites
1. Python 3.8+
2. [Ollama](https://ollama.ai/) installed on your machine
## Installation
1. Clone the repository and navigate to the project:
```bash
cd youtube-rag
```
2. Install dependencies:
```bash
pip install -r requirements.txt
```
3. Start Ollama (download llama2 model):
```bash
# In a separate terminal
ollama serve
ollama pull llama2
```
## Usage
1. Run the Streamlit app:
```bash
streamlit run app.py
```
2. Open your browser to `http://localhost:8501`
3. Paste a YouTube video URL in the sidebar
4. Click "Process Video"
5. Ask questions about the video content!
## Project Structure
```
youtube-rag/
├── app.py              # Streamlit frontend
├── rag_pipeline.py    # RAG pipeline (embeddings, vector store, QA)
├── transcript.py      # YouTube transcript extraction
├── requirements.txt   # Dependencies
├── .env               # Environment variables
└── README.md          # This file
```
## Configuration
Edit `.env` to customize:
```env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama2
```
You can also use other Ollama models:
- `mistral`
- `codellama`
- `orca-mini`
## Troubleshooting
### "Failed to get transcript"
- Some videos don't have captions/subtitles enabled
- Try a different video with closed captions
### Ollama connection error
- Make sure Ollama is running: `ollama serve`
- Check the base URL in `.env`
### Slow responses
- First query downloads model to memory
- Subsequent queries are faster
- Try a smaller model like `orca-mini`
## License
MIT