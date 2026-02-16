import re
from datetime import datetime

def extract_years_of_experience(text: str) -> float:
    """
    Extract total years of experience using regex patterns.
    - Pattern 1: "X years" or "X+ years"
    - Pattern 2: Date ranges "2019 - 2023"
    """
    if not text:
        return 0.0
        
    text_lower = text.lower()
    
    # Method 1: Explicit mentions (e.g., "5+ years of experience")
    # We look for the maximum number mentioned near "experience" or "years"
    # This is a heuristic and can be noisy.
    
    explicit_pattern = r"(\d+(\.\d+)?)\+?\s*(?:years|yrs)"
    matches = re.findall(explicit_pattern, text_lower)
    
    max_explicit_years = 0.0
    for match in matches:
        try:
            val = float(match[0])
            # Filter out unrealistic numbers (e.g., "2023 years")
            if val < 40: 
                if val > max_explicit_years:
                    max_explicit_years = val
        except:
            pass
            
    # Method 2: Date Parsing (Simple)
    # Look for 4-digit years YYYY
    # Calculate span between min and max year found in "Experience" section would be ideal
    # But here we just look broadly.
    
    year_pattern = r"\b(19|20)\d{2}\b"
    years_found = [int(y) for y in re.findall(year_pattern, text)]
    
    calculated_years = 0.0
    if years_found:
        min_year = min(years_found)
        max_year = datetime.now().year
        
        # If the latest year found is close to current year, assume 'Present'
        # Heuristic: Span = (Max Found or Current) - Min Found
        # But we should be careful of graduation years etc. 
        # Ideally we only parse within 'Experience' section.
        # For this simple version, we'll bank on the explicit mention being more accurate
        # if available, otherwise fallback to date span if reasonable.
        
        span = max_year - min_year
        if 0 < span < 40:
             calculated_years = float(span)

    # Return the max of reasonable findings
    return max(max_explicit_years, calculated_years)

def extract_required_experience(jd_text: str) -> float:
    """
    Extract required years of experience from JD.
    """
    if not jd_text:
        return 0.0
        
    # Look for "X+ years" or "X-Y years"
    pattern = r"(\d+)(?:-|\s*to\s*)?(\d+)?\+?\s*(?:years|yrs)"
    matches = re.finditer(pattern, jd_text.lower())
    
    required_years = 0.0
    for match in matches:
        # Take the lower bound (e.g., "3-5 years" -> 3)
        try:
            val = float(match.group(1))
            if val < 20: # Sanity check
                # We usually want the first mention of experience requirement
                required_years = val
                break
        except:
            continue
            
    return required_years

def evaluate_experience_match(resume_text: str, jd_text: str) -> dict:
    """
    Compare resume experience against JD requirements.
    """
    resume_exp = extract_years_of_experience(resume_text)
    required_exp = extract_required_experience(jd_text)
    
    # Score calculation
    # If One meets or exceeds requirement: 100%
    # If 0 required: 100% (assuming entry level or unspecified)
    # Else: percentage of requirement met
    
    if required_exp == 0:
        match_score = 100.0
    elif resume_exp >= required_exp:
        match_score = 100.0
    else:
        match_score = (resume_exp / required_exp) * 100.0
        
    return {
        "resume_years": resume_exp,
        "required_years": required_exp,
        "match_score": round(match_score, 2)
    }
