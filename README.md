# AI Resume Analyzer

AI Resume Analyzer is a web app that analyzes software developer resumes in Germany using AI.  
It extracts text from PDFs and provides skill gap analysis, suggestions, and a score.  

![Screenshot]

![Upload Page](Screenshot1.png)
*Upload PDF page*

![AI Analysis Result](Screenshot2.png)
*Analysis result page* 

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
1. Clone repo  
```bash
git clone https://github.com/YOUR_USERNAME/ai_resume_analyzer.git
cd ai_resume_analyzer