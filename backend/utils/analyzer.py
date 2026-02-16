from utils.preprocess import preprocess_text
from utils.keyword_engine import calculate_keyword_score
from utils.semantic_engine import compute_semantic_similarity
from utils.section_parser import extract_sections, evaluate_section_quality
from utils.skill_gap import analyze_skill_gap
from utils.ai_detector import detect_ai_content
from utils.experience_engine import evaluate_experience_match
from utils.role_classifier import predict_resume_role

def analyze_resume(resume_text: str, jd_text: str, filename: str = "N/A") -> dict:
    """
    Orchestrate the entire ATS analysis pipeline.
    """
    if not resume_text:
        return {"error": "Empty resume text"}
        
    # 1. Preproccessing
    clean_resume = preprocess_text(resume_text)
    clean_jd = preprocess_text(jd_text)
    
    # 2. Engines Execution
    
    # Keyword Score (Target: 30%)
    keyword_score = calculate_keyword_score(clean_resume, clean_jd)
    
    # Semantic Score (Target: 40%)
    semantic_score = compute_semantic_similarity(resume_text, jd_text)
    
    # Skill Gap (Weighted) (Target: 20%)
    skill_analysis = analyze_skill_gap(resume_text, jd_text)
    skill_score = float(skill_analysis.get("score", 0.0))
    
    # Section Quality (Target: 10%)
    sections = extract_sections(resume_text)
    section_scores = evaluate_section_quality(sections)
    section_score = float(section_scores.get("overall", 0.0))
    
    # Experience Match (Informational)
    experience_analysis = evaluate_experience_match(resume_text, jd_text)
    
    # Role Classification (Informational)
    role_analysis = predict_resume_role(clean_resume)
    
    # AI Detection (Informational)
    ai_analysis = detect_ai_content(resume_text)
    ai_probability = ai_analysis.get("ai_probability", 0.0)
    
    # 3. Final Weighted Score Calculation
    # Weights: Semantic 40%, Keyword 30%, Skill 20%, Section 10%
    
    final_score = (
        (semantic_score * 0.40) +
        (keyword_score * 0.30) +
        (skill_score * 0.20) +
        (section_score * 0.10)
    )
    
    return {
        "filename": filename,
        "final_score": round(final_score, 2),
        "scores": {
            "semantic": semantic_score,
            "keyword": keyword_score,
            "skill": skill_score,
            "section": section_score,
            "experience": experience_analysis.get("match_score", 0.0)
        },
        "details": {
            "skills": skill_analysis,
            "sections": section_scores,
            "experience": experience_analysis,
            "role_fit": role_analysis,
            "ai_probability": ai_probability,
            "ai_details": ai_analysis.get("details", {})
        }
    }
