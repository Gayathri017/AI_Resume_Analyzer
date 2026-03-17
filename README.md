# AI Resume Analyzer

AI Resume Analyzer is a web app that analyzes software developer resumes in Germany using AI.  
It extracts text from PDFs and provides skill gap analysis, suggestions, and a score.  

## Screenshots

![Upload PDF page](Screenshot1.png)
![Analysis result page](Screenshot2.png)

## Features
- Upload PDF resumes easily
- Get dynamic AI-based skill analysis
- Shows skill gaps, improvement suggestions, and score
- Works even without OpenAI API key (mock mode for demo)

## Tech Stack
- Python, FastAPI
- Jinja2 templates
- PyPDF2 for PDF parsing
- OpenAI GPT-3.5 (optional)

## Run Locally

# 1. Clone repo
git clone https://github.com/Gayathri017/AI_Resume_Analyzer.git
cd ai_resume_analyzer

# 2. Create virtual environment and activate it
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Add .env file (optional, for real AI)
# OpenAI API key:
OPENAI_API_KEY=sk-XXXX

# 5. Run the app
uvicorn main:app --reload

# 6. Open your browser at http://127.0.0.1:8000/ and upload a PDF

## Notes
- If no OpenAI API key or quota is available, the app uses dynamic mock responses for demo purposes.
- Ideal for portfolio showcases and recruiter demos.