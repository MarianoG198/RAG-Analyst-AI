import os
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()
try:
    embed = GoogleGenerativeAIEmbeddings(model="embedding-001")
    res = embed.embed_query("hola mundo")
    print("¡CONEXIÓN EXITOSA! El problema no es la Key.")
except Exception as e:
    print(f"ERROR DE CONEXIÓN: {e}")