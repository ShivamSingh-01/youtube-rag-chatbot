from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq
from langchain.chains import RetrievalQA
from langchain_core.prompts import PromptTemplate
import os
from dotenv import load_dotenv

load_dotenv()


class RAGPipeline:

    def __init__(self):

        # Free Local Embeddings (No Ollama needed)
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        # Groq LLM (Free)
        self.llm = ChatGroq(
            groq_api_key=os.getenv("GROQ_API_KEY"),
            model_name="llama-3.1-8b-instant"
        )

        self.vectorstore = None

        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=100,
            length_function=len,
        )


    def create_vectorstore(self, transcript):

        chunks = self.text_splitter.split_text(transcript)

        self.vectorstore = FAISS.from_texts(
            chunks,
            self.embeddings
        )

        return len(chunks)


    def get_retriever(self, k=3):

        if not self.vectorstore:
            raise ValueError("Vectorstore not created. Process a transcript first.")

        return self.vectorstore.as_retriever(
            search_kwargs={"k": k}
        )


    def get_qa_chain(self):

        prompt_template = """You are a helpful AI assistant that answers questions based only on the provided video transcript context.

Context from video:
{context}

Question:
{question}

Instructions:
- Answer ONLY based on the context provided
- If the answer is not in the context, say "I couldn't find this information in the video"
- Be concise and clear

Answer:
"""

        prompt = PromptTemplate(
            template=prompt_template,
            input_variables=["context", "question"]
        )

        return RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=self.get_retriever(),
            chain_type_kwargs={"prompt": prompt},
            return_source_documents=True
        )


    def ask_question(self, question):

        qa_chain = self.get_qa_chain()

        result = qa_chain({"query": question})

        return result["result"], result["source_documents"]