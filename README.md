# 🤖 RAG Analyst AI: Analizador de Documentos con Llama 3.3 & Groq

Este es un proyecto de **Generative AI** de nivel profesional que utiliza una arquitectura **RAG (Retrieval-Augmented Generation)** para permitir conversaciones fluidas y precisas con documentos PDF. 

La aplicación destaca por su **ultra-baja latencia**, combinando la potencia de procesamiento de Groq con la eficiencia de los embeddings locales de Hugging Face.

## 🚀 Características Principales
- **Procesamiento de PDF:** Extracción y segmentación inteligente de texto.
- **Base de Datos Vectorial:** Implementación de **FAISS** para una búsqueda de similitud ultra rápida.
- **Arquitectura Híbrida:** - **Embeddings:** `all-MiniLM-L6-v2` de Hugging Face (ejecución local).
  - **LLM:** `Llama-3.3-70b-versatile` a través de la infraestructura de **Groq**.
- **Interfaz Moderna:** UI interactiva desarrollada con **Streamlit**.

## 🛠️ Stack Tecnológico
- **Lenguaje:** Python 3.10+
- **Orquestador:** LangChain (LCEL)
- **IA/LLM:** Groq API / Meta Llama 3.3
- **Embeddings:** Sentence Transformers (Hugging Face)
- **Vector Store:** FAISS
- **Frontend:** Streamlit

## 📋 Requisitos Previos
Antes de comenzar, asegúrate de tener:
- Una API Key de [Groq Cloud](https://console.groq.com/).
- Python instalado en tu sistema.

