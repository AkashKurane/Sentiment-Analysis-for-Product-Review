import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np
import re

def clean_text(text):
    """Remove HTML tags and line breaks from text."""
    text = re.sub(r"<.*?>", "", str(text))
    text = text.replace("\n", " ").replace("\r", " ")
    return text.strip()

def extract_top_keywords(text, num_keywords=15):
    """
    Uses TF-IDF to extract the most significant keywords from text.
    Accepts either a string or pandas Series.
    """
    if isinstance(text, pd.Series):
        text = " ".join(text.astype(str))
    if not text.strip():
        return []

    text = clean_text(text)

    vectorizer = TfidfVectorizer(stop_words="english", max_features=100)
    tfidf_matrix = vectorizer.fit_transform([text])
    feature_names = vectorizer.get_feature_names_out()
    scores = tfidf_matrix.toarray().flatten()

    keywords = sorted(zip(feature_names, scores), key=lambda x: x[1], reverse=True)
    return [[kw, float(round(score, 4))] for kw, score in keywords[:num_keywords]]
