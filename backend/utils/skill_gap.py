import re

# Predefined Common Technical Skills (Extend as needed)
COMMON_SKILLS = {
    "python", "java", "c++", "c#", "javascript", "typescript", "ruby", "php", "swift", "kotlin", "go", "rust",
    "html", "css", "sql", "nosql", "mongodb", "postgresql", "mysql", "oracle", "redis",
    "react", "angular", "vue", "node.js", "django", "flask", "fastapi", "spring", "asp.net",
    "aws", "azure", "gcp", "docker", "kubernetes", "jenkins", "terraform", "git", "github", "gitlab",
    "machine learning", "deep learning", "nlp", "computer vision", "tensorflow", "pytorch", "scikit-learn", "pandas", "numpy",
    "data analysis", "data science", "big data", "hadoop", "spark",
    "agile", "scrum", "kanban", "jira", "confluence",
    "linux", "bash", "shell scripting", "rest api", "graphql", "microservices"
}

def extract_skills(text: str) -> set:
    """
    Extract skills from text based on the predefined list.
    """
    found_skills = set()
    if not text:
        return found_skills
        
    text_lower = text.lower()
    
    # Check for each skill (exact match or word boundary match)
    for skill in COMMON_SKILLS:
        # Create a pattern to match whole words/phrases
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text_lower):
            found_skills.add(skill)
            
    return found_skills

def analyze_skill_gap(resume_text: str, jd_text: str) -> dict:
    """
    Compare resume skills against JD skills.
    
    Includes WEIGHTING:
    - If a skill appears frequently in JD (e.g. > 2 times), it's considered 'Critical'.
    - Critical skills carry double weight in scoring.
    """
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd_text)
    
    if not jd_skills:
        return {
            "score": 0.0,
            "missing_skills": [],
            "matching_skills": list(resume_skills)
        }
        
    # Determine skill weights from JD
    jd_lower = jd_text.lower()
    skill_weights = {}
    total_weight = 0
    
    for skill in jd_skills:
        # Simple frequency count of skill in JD
        # We assume extract_skills gave us the base forms, we search for them
        pattern = r'\b' + re.escape(skill) + r'\b'
        count = len(re.findall(pattern, jd_lower))
        
        # If mentioned more than twice, it's high priority
        if count > 2:
            weight = 2.0
        else:
            weight = 1.0
            
        skill_weights[skill] = weight
        total_weight += weight
        
    # Calculate Score
    earned_weight = 0
    matching_skills = []
    missing_skills = []
    
    for skill in jd_skills:
        if skill in resume_skills:
            earned_weight += skill_weights[skill]
            matching_skills.append(skill)
        else:
            missing_skills.append(skill)
            
    if total_weight == 0:
        match_percentage = 0.0
    else:
        match_percentage = (earned_weight / total_weight) * 100
    
    return {
        "score": round(match_percentage, 2),
        "missing_skills": missing_skills,
        "matching_skills": matching_skills
    }
