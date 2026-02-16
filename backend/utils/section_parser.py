import re

def extract_sections(text: str) -> dict:
    """
    Parse resume text into sections using regex headers.
    Returns a dictionary with section names and their content.
    """
    if not text:
        return {}
    
    sections = {
        "contact": "",
        "skills": "",
        "experience": "",
        "education": "",
        "projects": "",
        "certifications": ""
    }
    
    # Regex patterns for headers
    patterns = {
        "skills": r"(?i)(skills|technologies|technical skills|key skills|competencies)",
        "experience": r"(?i)(experience|work experience|employment|history|professional experience)",
        "education": r"(?i)(education|academic background|qualifications|university|college|degrees)",
        "projects": r"(?i)(projects|academic projects|personal projects)",
        "certifications": r"(?i)(certifications|certificates|licenses|courses)"
    }
    
    # Find start indices of each section
    indices = []
    for key, pattern in patterns.items():
        matches = list(re.finditer(pattern, text))
        if matches:
            # Taking the last match might be risky if the word appears in content.
            # Assuming headers are usually at the start of lines or distinct lines.
            # Let's try to capture matches that are on their own line or start a line.
            for match in matches:
                 indices.append((match.start(), key))
    
    indices.sort()
    
    # Extract content between indices
    for i in range(len(indices)):
        start_idx = indices[i][0]
        section_name = indices[i][1]
        
        # End index is the start of the next section or end of text
        end_idx = indices[i+1][0] if i + 1 < len(indices) else len(text)
        
        # Extract content (excluding the header itself roughly)
        content = text[start_idx:end_idx].split('\n', 1)[-1].strip()
        sections[section_name] += content + "\n"
        
    # If no sections found, putting everything in 'experience' or just generic might be safer?
    # For now, if sections are empty, we leave them empty.
    
    return sections

def evaluate_section_quality(sections: dict) -> dict:
    """
    Score the quality of each section based on length and keyword density.
    """
    scores = {}
    total_score = 0
    
    weights = {
        "skills": 0.25,
        "experience": 0.35,
        "education": 0.20,
        "projects": 0.20
    }
    
    for section, weight in weights.items():
        content = sections.get(section, "")
        if len(content) > 50: # Arbitrary threshold for "good" content
            score = 100
        elif len(content) > 10:
            score = 50
        else:
            score = 0
            
        scores[section] = score
        total_score += score * weight
        
    scores["overall"] = round(total_score, 2)
    return scores
