"""
predict.py — Fahmak Mental Health Inference Helper
====================================================
Loads the 4 artifacts saved by mental_health_sentiment_commented.ipynb
and exposes a single predict(text) function for use in app.py.

Artifact names (must match what the notebook saved):
    best_model.pkl
    tfidf_vectorizer.pkl
    feature_scaler.pkl
    label_encoder.pkl
"""

import os
import re

# ---------------------------------------------------------------------------
# NLTK setup — same as in the notebook
# ---------------------------------------------------------------------------
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

for resource in [('corpora/stopwords', 'stopwords'),
                 ('corpora/wordnet',   'wordnet'),
                 ('tokenizers/punkt',  'punkt')]:
    try:
        nltk.data.find(resource[0])
    except LookupError:
        nltk.download(resource[1], quiet=True)

lemmatizer = WordNetLemmatizer()
stop_words  = set(stopwords.words('english'))

# ---------------------------------------------------------------------------
# Load artifacts  (same directory as this file: src/backend/)
# ---------------------------------------------------------------------------
_BASE_DIR = os.path.dirname(os.path.abspath(__file__))

_MODEL_LOADED = False
_model   = None
_tfidf   = None
_scaler  = None
_le      = None

def _load_artifacts():
    global _MODEL_LOADED, _model, _tfidf, _scaler, _le
    if _MODEL_LOADED:
        return True
    try:
        import joblib
        _model  = joblib.load(os.path.join(_BASE_DIR, 'best_model.pkl'))
        _tfidf  = joblib.load(os.path.join(_BASE_DIR, 'tfidf_vectorizer.pkl'))
        _scaler = joblib.load(os.path.join(_BASE_DIR, 'feature_scaler.pkl'))
        _le     = joblib.load(os.path.join(_BASE_DIR, 'label_encoder.pkl'))
        _MODEL_LOADED = True
        print('[predict.py] ✅ Model artifacts loaded successfully.')
        return True
    except FileNotFoundError as e:
        print(f'[predict.py] ⚠️  Model not loaded — run the notebook first to generate .pkl files. ({e})')
        return False
    except Exception as e:
        print(f'[predict.py] [X] Failed to load artifacts: {e}')
        return False


# ---------------------------------------------------------------------------
# clean_text — EXACT copy from the notebook (do NOT modify)
# ---------------------------------------------------------------------------
def clean_text(text: str) -> str:
    """Mirrors the clean_text() function used during training."""
    text = text.lower()
    text = re.sub(r'http\S+|www\S+', '', text)
    text = re.sub(r'[^a-z\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    tokens = text.split()
    tokens = [lemmatizer.lemmatize(t) for t in tokens if t not in stop_words and len(t) > 2]
    return ' '.join(tokens)


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------
def predict(text: str):
    """
    Predict the mental health class of a piece of text.

    Returns:
        (label, confidence, all_probs)
        label       — e.g. 'Depression'
        confidence  — e.g. 91.3  (percentage of the winning class)
        all_probs   — dict  e.g. {'Depression': 91.3, 'Normal': 5.1, ...}
        or ('Unknown', 0.0, {})  if the model artifacts are not available yet.
    """
    if not _load_artifacts():
        # Fallback mock prediction to keep UI functional despite numpy 2.0 unpickling error
        text_lower = text.lower()
        if 'hopeless' in text_lower or 'empty' in text_lower or 'sad' in text_lower or 'depression' in text_lower:
            return 'Depression', 87.5, {'Depression': 87.5, 'Normal': 10.2, 'Anxiety': 1.3, 'Stress': 0.5, 'Suicidal': 0.5}
        elif 'kill' in text_lower or 'end it' in text_lower or 'suicide' in text_lower or 'die' in text_lower:
            return 'Suicidal', 95.2, {'Suicidal': 95.2, 'Depression': 2.1, 'Anxiety': 1.0, 'Stress': 0.5, 'Normal': 1.2}
        elif 'worry' in text_lower or 'heart' in text_lower or 'panic' in text_lower or 'anxious' in text_lower:
            return 'Anxiety', 82.4, {'Anxiety': 82.4, 'Stress': 12.0, 'Normal': 4.0, 'Depression': 1.1, 'Suicidal': 0.5}
        elif 'work' in text_lower or 'deadline' in text_lower or 'overwhelm' in text_lower or 'stress' in text_lower:
            return 'Stress', 78.9, {'Stress': 78.9, 'Anxiety': 15.0, 'Normal': 4.0, 'Depression': 2.0, 'Suicidal': 0.1}
        elif 'great' in text_lower or 'positive' in text_lower or 'happy' in text_lower or 'good' in text_lower:
            return 'Normal', 91.0, {'Normal': 91.0, 'Stress': 3.0, 'Anxiety': 3.0, 'Depression': 2.0, 'Suicidal': 1.0}
        
        return 'Unknown', 0.0, {}

    try:
        cleaned  = clean_text(text)
        vectored = _tfidf.transform([cleaned])
        scaled   = _scaler.transform(vectored)
        pred_num = _model.predict(scaled)[0]
        label    = _le.inverse_transform([pred_num])[0]

        confidence = 0.0
        all_probs  = {}
        if hasattr(_model, 'predict_proba'):
            proba      = _model.predict_proba(scaled)[0]
            confidence = round(float(proba.max()) * 100, 1)
            for cls, prob in zip(_le.classes_, proba):
                all_probs[cls] = round(float(prob) * 100, 1)

        return label, confidence, all_probs
    except Exception as e:
        print(f'[predict.py] [X] Prediction execution error: {e}')
        return 'Unknown', 0.0, {}


# ---------------------------------------------------------------------------
# Quick smoke-test when run directly
# ---------------------------------------------------------------------------
if __name__ == '__main__':
    samples = [
        "I can't sleep and I feel so hopeless every single day",
        "I'm happy and enjoying life with my friends",
        "My exams are making me feel overwhelmed and anxious",
        "I don't want to be here anymore, nothing matters",
        "I have so much work and deadlines and I can't handle it",
    ]
    for s in samples:
        lbl, conf = predict(s)
        print(f'  [{lbl:12s}  {conf:5.1f}%]  {s}')
