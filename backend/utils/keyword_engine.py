from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def calculate_keyword_score(resume_text: str, job_description: str) -> float:
    """
    Calculate keyword match score between resume and job description
    using TF-IDF and Cosine Similarity.
    
    Returns a score between 0 and 100.
    """
    if not resume_text or not job_description:
        return 0.0

    # Combine texts for vectorization
    corpus = [resume_text, job_description]
    
    # Vectorize
    vectorizer = TfidfVectorizer()
    try:
        tfidf_matrix = vectorizer.fit_transform(corpus)
    except ValueError:
        # Handle case where vocabulary is empty
        return 0.0
        
    # Calculate Cosine Similarity
    # tfidf_matrix[0] is resume, tfidf_matrix[1] is JD
    similarity_matrix = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
    
    # Extract score (0 to 1)
    similarity = similarity_matrix[0][0]
    
    # Convert to percentage
    score = round(similarity * 100, 2)
    
    return float(score)

def extract_top_keywords(text: str, top_n: int = 10) -> list:
    """
    Extract top N keywords from text based on TF-IDF scores.
    This helps in identifying missing keywords.
    """
    if not text:
        return []

    vectorizer = TfidfVectorizer(stop_words='english')
    try:
        tfidf_matrix = vectorizer.fit_transform([text])
    except ValueError:
        return []
    
    feature_names = vectorizer.get_feature_names_out()
    scores = tfidf_matrix.toarray().flatten()
    
    # Sort by score descending
    sorted_indices = np.argsort(scores)[::-1]
    
    top_keywords = []
    for idx in sorted_indices[:top_n]:
        top_keywords.append({
            "keyword": feature_names[idx],
            "score": float(scores[idx])
        })
        
    return top_keywords
