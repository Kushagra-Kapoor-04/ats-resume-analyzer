from typing import List, Dict
from utils.analyzer import analyze_resume

def rank_resumes(resumes: List[Dict[str, str]], jd_text: str) -> dict:
    """
    Rank a list of resumes against a job description.
    
    Args:
        resumes: List of dicts [{"filename": "...", "content": "..."}]
        jd_text: Job Description text
        
    Returns:
        Sorted list of candidates with scores.
    """
    scored_candidates = []
    
    for resume in resumes:
        filename = resume.get("filename", "Unknown")
        content = resume.get("content", "")
        
        # Analyze using the centralized analyzer which applies the weights:
        # 40% Semantic, 30% Keyword, 20% Skill, 10% Section
        result = analyze_resume(content, jd_text, filename)
        
        if "error" in result:
            continue
            
        candidate_summary = {
            "candidate_name": filename,
            "semantic_score": result["scores"]["semantic"],
            "keyword_score": result["scores"]["keyword"],
            "skill_match_score": result["scores"]["skill"],
            "section_score": result["scores"]["section"], # Adding section score for completeness based on 10% weight
            "final_score": result["final_score"],
            # Extra helpful info
            "role_fit": result["details"]["role_fit"]["role"]
        }
        
        scored_candidates.append(candidate_summary)
        
    # Sort by final score descending
    scored_candidates.sort(key=lambda x: x["final_score"], reverse=True)
    
    return {
        "rankings": scored_candidates
    }
