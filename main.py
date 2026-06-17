from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os
from analyzer import analyze_resume

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Resume Analyzer API Running!"}

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    # Save uploaded file
    pdf_path = f"temp_{file.filename}"
    with open(pdf_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Analyze
    result = analyze_resume(pdf_path)

    # Delete temp file
    os.remove(pdf_path)

    return {
        "filename": file.filename,
        "analysis": result
    }