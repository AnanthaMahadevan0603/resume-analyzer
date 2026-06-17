import fitz  # PyMuPDF
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

# Model
llm = ChatOllama(model="llama3.2")

def extract_text_from_pdf(pdf_path: str) -> str:
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def analyze_resume(pdf_path: str) -> str:
    # Extract text
    resume_text = extract_text_from_pdf(pdf_path)

    # Prompt
    prompt = f"""
    You are an expert HR recruiter. Analyze the following resume and provide:
    1. Strong points
    2. Missing skills
    3. Improvements needed
    4. Overall score out of 10

    Resume:
    {resume_text}
    """

    # AI Response
    response = llm.invoke([HumanMessage(content=prompt)])
    return response.content