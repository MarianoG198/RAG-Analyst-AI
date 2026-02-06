import streamlit as st
import os
from app.core.engine import ingest_text, ask_question

# Configuración de la página (esto le da el toque profesional)
st.set_page_config(page_title="RAG Analyst AI", page_icon="🤖", layout="wide")

st.title("🤖 RAG Analyst: Tu Documento Inteligente")
st.markdown("---")

# --- BARRA LATERAL (Sidebar) ---
with st.sidebar:
    st.header("Configuración")
    st.info("Sube un PDF para comenzar a chatear con su contenido.")
    
    uploaded_file = st.file_uploader("Cargar PDF", type="pdf")
    
    if uploaded_file:
        with st.spinner("Procesando documento..."):
            # Convertimos el PDF a texto (puedes usar tu lógica de main.py aquí)
            import io
            from pypdf import PdfReader
            
            reader = PdfReader(io.BytesIO(uploaded_file.read()))
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            
            # Llamamos a tu motor de ingesta
            status = ingest_text(text)
            st.success(status)

# --- CHAT INTERFACE ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# Mostrar historial de mensajes
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Entrada de usuario
if prompt := st.chat_input("¿Qué quieres saber sobre el documento?"):
    # Agregar mensaje del usuario al historial
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generar respuesta de la IA
    with st.chat_message("assistant"):
        with st.spinner("Pensando..."):
            try:
                # Llamamos a tu función de engine.py
                response = ask_question(prompt)
                st.markdown(response)
                st.session_state.messages.append({"role": "assistant", "content": response})
            except Exception as e:
                st.error(f"Error: {e}")
                if "429" in str(e):
                    st.warning("Has excedido la cuota gratuita. Espera 60 segundos y vuelve a intentarlo.")