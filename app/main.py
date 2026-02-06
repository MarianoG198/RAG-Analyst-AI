from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from app.core.engine import ingest_text, ask_question
import pypdf
import io

app = FastAPI(title="DocAnalyst AI - RAG System")

# Modelo para recibir la pregunta del usuario
class QueryRequest(BaseModel):
    question: str

@app.get("/")
def home():
    return {"message": "Bienvenido a tu Analista de Documentos con IA"}

@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):
    # 1. Validar que sea un PDF
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="El archivo debe ser un PDF")

    try:
        # 2. Leer el contenido del archivo subido
        content = await file.read()
        pdf_reader = pypdf.PdfReader(io.BytesIO(content))
        
        # 3. Extraer texto de todas las páginas
        full_text = ""
        for page in pdf_reader.pages:
            full_text += page.extract_text() + "\n"

        if not full_text.strip():
            raise HTTPException(status_code=400, detail="No se pudo extraer texto del PDF")

        # 4. Mandar el texto al motor RAG (engine.py)
        result = ingest_text(full_text)
        
        return {"status": "success", "message": "Documento procesado y guardado en la DB vectorial"}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al procesar: {str(e)}")

@app.post("/ask")
async def ask(request: QueryRequest):
    try:
        # Consultar al motor RAG
        answer = ask_question(request.question)
        return {"answer": answer}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al consultar: {str(e)}")