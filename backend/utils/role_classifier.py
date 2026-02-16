import os
import pickle
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Path to save trained model
MODEL_PATH = "models/role_classifier.pkl"
VECTORIZER_PATH = "models/tfidf_vectorizer.pkl"

# Categories
ROLES = [
    "Data Scientist",
    "Machine Learning Engineer",
    "Backend Developer", 
    "Frontend Developer",
    "DevOps Engineer"
]

# Dummy training data to bootstrap the model if not exists
# In production, this should be loaded from a dataset
def get_dummy_training_data():
    data = [
        ("Python, Machine Learning, Deep Learning, Pandas, Scikit-learn, Statistics, AI", "Data Scientist"),
        ("Data Analysis, SQL, Visualization, Tableau, Statistics, Python", "Data Scientist"),
        ("Deploy models, TensorFlow, PyTorch, Kubernetes, SageMaker, MLOps", "Machine Learning Engineer"),
        ("Model training, Neural Networks, NLP, Computer Vision, MLOps", "Machine Learning Engineer"),
        ("Python, Django, FastAPI, SQL, REST API, Microservices, Docker", "Backend Developer"),
        ("Java, Spring Boot, PostgreSQL, Microservices, AWS, API Design", "Backend Developer"),
        ("React, JavaScript, HTML, CSS, Redux, UI/UX, Component Library", "Frontend Developer"),
        ("Angular, TypeScript, HTML5, CSS3, Frontend, Web Development", "Frontend Developer"),
        ("CI/CD, Docker, Kubernetes, Jenkins, AWS, Terraform, Cloud, Bash", "DevOps Engineer"),
        ("Automate pipelines, Linux, Azure, Ansible, Scripting, Infrastructure", "DevOps Engineer")
    ]
    texts = [d[0] for d in data]
    labels = [d[1] for d in data]
    return texts, labels

class RoleClassifier:
    def __init__(self):
        self.model = None
        self.vectorizer = None
        self.load_model()

    def train_model(self):
        """
        Train a simple Logistic Regression model on dummy data.
        """
        print("Training Role Classifier...")
        texts, labels = get_dummy_training_data()
        
        self.vectorizer = TfidfVectorizer(stop_words='english', max_features=1000)
        X = self.vectorizer.fit_transform(texts)
        
        self.model = LogisticRegression()
        self.model.fit(X, labels)
        
        # Save model
        os.makedirs("models", exist_ok=True)
        with open(MODEL_PATH, "wb") as f:
            pickle.dump(self.model, f)
        with open(VECTORIZER_PATH, "wb") as f:
            pickle.dump(self.vectorizer, f)
            
        print("Model Trained and Saved.")

    def load_model(self):
        """
        Load trained model from disk.
        """
        if os.path.exists(MODEL_PATH) and os.path.exists(VECTORIZER_PATH):
            try:
                with open(MODEL_PATH, "rb") as f:
                    self.model = pickle.load(f)
                with open(VECTORIZER_PATH, "rb") as f:
                    self.vectorizer = pickle.load(f)
            except Exception as e:
                print(f"Error loading model: {e}")
                self.model = None
        else:
            # Auto-train if missing
            self.train_model()

    def predict_role(self, text: str) -> dict:
        """
        Predict the role for a given resume text.
        """
        if not self.model or not self.vectorizer:
            return {"role": "Unknown", "confidence": 0.0}
            
        if not text:
            return {"role": "Unknown", "confidence": 0.0}
            
        try:
            vector = self.vectorizer.transform([text])
            prediction = self.model.predict(vector)[0]
            probs = self.model.predict_proba(vector)[0]
            confidence = float(max(probs))
            
            return {
                "role": prediction,
                "confidence": round(confidence, 2)
            }
        except Exception as e:
            print(f"Prediction Error: {e}")
            return {"role": "Unknown", "confidence": 0.0}

# Global instance
classifier = RoleClassifier()

def predict_resume_role(text: str) -> dict:
    return classifier.predict_role(text)
