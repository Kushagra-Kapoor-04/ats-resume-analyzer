from sentence_transformers import SentenceTransformer, util

# Load model once at module level
try:
    print("Loading Sentence-Transformer model...")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    print("Model loaded.")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None

# Max characters to encode — encoding huge documents is the #1 bottleneck.
# all-MiniLM-L6-v2 has a 256 word-piece token limit anyway, so sending
# more text just wastes time. ~1500 chars ≈ 250 tokens.
MAX_CHARS = 1500

def compute_semantic_similarity(resume_text: str, jd_text: str) -> float:
    """
    Compute semantic similarity between resume and job description.
    Returns a score between 0 and 100.
    """
    if not model or not resume_text or not jd_text:
        return 0.0

    try:
        # Truncate to avoid slow encoding of huge documents
        r_text = resume_text[:MAX_CHARS]
        j_text = jd_text[:MAX_CHARS]

        embedding_1 = model.encode(r_text, convert_to_tensor=True, show_progress_bar=False)
        embedding_2 = model.encode(j_text, convert_to_tensor=True, show_progress_bar=False)

        similarity = util.pytorch_cos_sim(embedding_1, embedding_2)
        return float(similarity.item() * 100)
    except Exception as e:
        print(f"Error in semantic similarity: {e}")
        return 0.0
