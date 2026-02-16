import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
import string

# Download NLTK resources once at startup (silent if already present)
for resource, path in [
    ('punkt', 'tokenizers/punkt'),
    ('punkt_tab', 'tokenizers/punkt_tab'),
    ('stopwords', 'corpora/stopwords'),
    ('wordnet', 'corpora/wordnet'),
]:
    try:
        nltk.data.find(path)
    except LookupError:
        nltk.download(resource, quiet=True)

# Pre-cache expensive objects at module level
_lemmatizer = WordNetLemmatizer()
_stop_words = set(stopwords.words('english'))

def preprocess_text(text: str) -> str:
    """
    Clean and preprocess text:
    1. Lowercase
    2. Tokenize
    3. Remove punctuation & special characters
    4. Remove stopwords
    5. Lemmatize
    """
    if not text:
        return ""

    text = text.lower()
    tokens = word_tokenize(text)

    processed_tokens = []
    for token in tokens:
        if token in string.punctuation:
            continue
        if not token.isalnum():
            continue
        if token in _stop_words:
            continue
        processed_tokens.append(_lemmatizer.lemmatize(token))

    return " ".join(processed_tokens)
