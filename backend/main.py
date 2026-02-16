from fastapi import FastAPI, UploadFile, File, Form, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from typing import List
from io import BytesIO
import uvicorn
import traceback
import json

from utils.report_generator import generate_pdf_report

# Import Utils
from utils.extractor import extract_text
from utils.analyzer import analyze_resume
from utils.ranking_engine import rank_resumes
from utils.role_classifier import predict_resume_role

app = FastAPI(title="AI Hiring Assistant API", version="2.0.0")

# CORS Setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "AI Hiring Assistant Backend is Running"}

@app.post("/analyze")
async def analyze_resume_endpoint(
    resume_file: UploadFile = File(...),
    job_description: str = Form(...)
):
    """
    Analyze a single resume against a job description.
    Returns detailed scores, skill gaps, and AI detection.
    """
    try:
        content = await extract_text(resume_file)
        if not content:
            raise HTTPException(status_code=400, detail="Could not extract text from file.")
            
        result = analyze_resume(content, job_description, resume_file.filename)
        return result

    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/rank")
async def rank_resumes_endpoint(
    resume_files: List[UploadFile] = File(...),
    job_description: str = Form(...)
):
    """
    Upload multiple resumes and rank them against a JD.
    """
    try:
        if not resume_files:
             raise HTTPException(status_code=400, detail="No files uploaded.")

        extracted_resumes = []
        for file in resume_files:
            content = await extract_text(file)
            if content:
                extracted_resumes.append({
                    "filename": file.filename,
                    "content": content
                })
        
        if not extracted_resumes:
             raise HTTPException(status_code=400, detail="Could not extract text from any file.")
             
        # Rank them
        ranking_result = rank_resumes(extracted_resumes, job_description)
        
        return ranking_result

    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/predict-role")
async def predict_role_endpoint(
    resume_file: UploadFile = File(...)
):
    """
    Predict the job role category for a resume.
    """
    try:
        content = await extract_text(resume_file)
        if not content:
            raise HTTPException(status_code=400, detail="Could not extract text.")
            
        role_analysis = predict_resume_role(content)
        return {
            "filename": resume_file.filename,
            "role": role_analysis["role"],
            "confidence": role_analysis["confidence"]
        }
        
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/download-report")
async def download_report(request: Request):
    """
    Generate a downloadable PDF report from analysis results.
    Accepts the full result JSON from /analyze.
    """
    try:
        result_data = await request.json()
        pdf_bytes = generate_pdf_report(result_data)

        return StreamingResponse(
            BytesIO(pdf_bytes),
            media_type="application/pdf",
            headers={
                "Content-Disposition": 'attachment; filename="ATS_Report.pdf"'
            },
        )
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
