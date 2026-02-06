import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# 1. Configuración inicial
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

def get_embeddings():
    """Usamos un modelo de Hugging Face que corre localmente y es gratuito."""
    # Este modelo es ligero, profesional y muy común en proyectos RAG
    return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

def ingest_text(text: str):
    """Procesa el PDF y crea la base de datos FAISS."""
    embeddings = get_embeddings()
    
    # Dividimos el texto de forma inteligente
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    docs = text_splitter.create_documents([text])
    
    # Creamos y guardamos la base de datos vectorial
    vectorstore = FAISS.from_documents(docs, embeddings)
    vectorstore.save_local("faiss_index")
    return "✅ Documento procesado con éxito"

def ask_question(query: str):
    """Carga la DB y consulta a Llama 3 vía Groq."""
    embeddings = get_embeddings()
    
    # Cargamos FAISS (allow_dangerous_deserialization es necesario para cargar localmente)
    vectorstore = FAISS.load_local(
        "faiss_index", 
        embeddings, 
        allow_dangerous_deserialization=True
    )
    
    # Configuramos Groq con Llama 3 (El modelo más potente disponible en Groq)
    llm = ChatGroq(
        temperature=0, 
        groq_api_key=GROQ_API_KEY, 
        model_name="llama-3.3-70b-versatile"
    )

    # Prompt profesional
    template = """Eres un asistente experto en análisis de documentos. 
    Usa el siguiente contexto para responder la pregunta del usuario de forma precisa.
    
    Contexto:
    {context}
    
    Pregunta: {question}
    
    Respuesta útil:"""
    
    prompt = ChatPromptTemplate.from_template(template)

    # Cadena de ejecución (LCEL)
    chain = (
        {"context": vectorstore.as_retriever(search_kwargs={"k": 5}), "question": RunnablePassthrough()}
        | prompt 
        | llm 
        | StrOutputParser()
    )
    
    return chain.invoke(query)