from fastapi import FastAPI, File, UploadFile, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import PyPDF2
from openai import OpenAI
from dotenv import load_dotenv
import os
import random

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY else None

app = FastAPI(title="AI Resume Analyzer")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/analyze_resume/", response_class=HTMLResponse)
async def analyze_resume(request: Request, file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        return HTMLResponse(content="<h3>Only PDF files are allowed!</h3>", status_code=400)

    try:
        pdf_reader = PyPDF2.PdfReader(file.file)
        text = "".join([p.extract_text() + "\n" for p in pdf_reader.pages if p.extract_text()])
    except Exception as e:
        return HTMLResponse(content=f"<h3>Error reading PDF: {e}</h3>", status_code=500)

    if not text.strip():
        return HTMLResponse(content="<h3>PDF contains no extractable text!</h3>", status_code=400)

    prompt = f"Analyze this resume for a software developer role in Germany. Provide skill gaps, suggestions, and a score:\n\n{text}"

    try:
        if client:
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.5
            )
            ai_result = response.choices[0].message.content
        else:
            raise Exception("No API key")
    except Exception:
        # Dynamic mock response
        skills = ["Python", "FastAPI", "REST APIs", "SQL", "Docker", "Git"]
        gaps = random.sample(["Git", "Docker", "Unit Testing", "Kubernetes", "CI/CD", "Cloud"], 2)
        score = random.randint(70, 95)
        first_line = text.split("\n")[0] if text else "Resume text"

        ai_result = (
            f"Skills: {', '.join(skills)}\n"
            f"Skill gaps: {', '.join(gaps)}\n"
            f"Score: {score}/100\n"
            f"Suggestions: Focus on learning missing skills and adding real-world projects.\n"
            f"First line of resume: {first_line}\n"
            "Note: This is a mock response for portfolio/demo purposes."
        )

    return HTMLResponse(content=f"""
        <h1>AI Resume Analysis Result</h1>
        <h3>File: {file.filename}</h3>
        <pre>{ai_result}</pre>
        <a href="/">Analyze another resume</a>
    """)