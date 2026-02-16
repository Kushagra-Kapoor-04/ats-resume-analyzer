import numpy as np
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize

def calculate_sentence_length_variance(text: str) -> float:
    """
    AI text often has uniform sentence length.
    Low variance indicates potential AI generation.
    """
    sentences = sent_tokenize(text)
    if not sentences:
        return 0.0
        
    lengths = [len(word_tokenize(sent)) for sent in sentences]
    variance = np.var(lengths)
    return variance

def calculate_vocabulary_richness(text: str) -> float:
    """
    Calculate Type-Token Ratio (TTR).
    Lower TTR might indicate simpler, potentially AI-generated text (though modern AI is good at this).
    """
    tokens = word_tokenize(text.lower())
    if not tokens:
        return 0.0
        
    unique_tokens = set(tokens)
    ttr = len(unique_tokens) / len(tokens)
    return ttr

def calculate_repetition_score(text: str) -> float:
    """
    Detect repetition of phrases. (Simplified)
    """
    # Placeholder for more complex repetition logic
    # Here we just check for repeated n-grams could be implemented
    return 0.0

def detect_ai_content(text: str) -> dict:
    """
    Aggregates heuristics to estimate AI probability.
    Note: This is a basic heuristic, not a trained classifier.
    """
    if not text:
        return {"ai_probability": 0.0, "details": {}}
        
    variance = calculate_sentence_length_variance(text)
    ttr = calculate_vocabulary_richness(text)
    
    # Heuristic scoring (Experimental)
    # Low variance -> High AI prob
    # Low TTR -> High AI prob
    
    ai_score = 0
    
    # Detailed logic adjustment needed for real production use
    # Below are arbitrary thresholds for demonstration
    if variance < 5:
        ai_score += 40
    elif variance < 10:
        ai_score += 20
        
    if ttr < 0.4:
        ai_score += 30
    elif ttr < 0.6:
        ai_score += 10
        
    # Cap at 100
    ai_score = min(ai_score, 100)
    
    return {
        "ai_probability": round(ai_score, 2),
        "details": {
            "sentence_variance": round(variance, 2),
            "vocabulary_richness": round(ttr, 2)
        }
    }
