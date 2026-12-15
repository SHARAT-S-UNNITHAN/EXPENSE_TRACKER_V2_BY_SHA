"""Shared, lazily initialised helpers for expense category prediction.

Importing this module never downloads NLTK data, trains a model, or reads the
dataset from disk.  Everything is initialised on first use so Django can boot
in environments where the optional NLP data is unavailable.
"""

import os
import re
import tempfile
import threading
from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DATASET_PATH = Path(__file__).resolve().parent.parent / 'dataset.csv'
MAX_DESCRIPTION_LENGTH = 500
MAX_CATEGORY_LENGTH = 100

# Small built-in fallback so prediction still works without NLTK corpora.
_FALLBACK_STOP_WORDS = frozenset({
    'a', 'about', 'above', 'after', 'again', 'against', 'all', 'am', 'an', 'and',
    'any', 'are', 'as', 'at', 'be', 'because', 'been', 'before', 'being', 'below',
    'between', 'both', 'but', 'by', 'can', 'did', 'do', 'does', 'doing', 'down',
    'during', 'each', 'few', 'for', 'from', 'further', 'had', 'has', 'have',
    'having', 'he', 'her', 'here', 'hers', 'herself', 'him', 'himself', 'his',
    'how', 'i', 'if', 'in', 'into', 'is', 'it', 'its', 'itself', 'just', 'me',
    'more', 'most', 'my', 'myself', 'no', 'nor', 'not', 'now', 'of', 'off', 'on',
    'once', 'only', 'or', 'other', 'our', 'ours', 'ourselves', 'out', 'over',
    'own', 'same', 'she', 'should', 'so', 'some', 'such', 'than', 'that', 'the',
    'their', 'theirs', 'them', 'themselves', 'then', 'there', 'these', 'they',
    'this', 'those', 'through', 'to', 'too', 'under', 'until', 'up', 'very',
    'was', 'we', 'were', 'what', 'when', 'where', 'which', 'while', 'who', 'whom',
    'why', 'will', 'with', 'you', 'your', 'yours', 'yourself', 'yourselves',
})

_nltk_lock = threading.Lock()
_nltk_loaded = False
_stop_words = _FALLBACK_STOP_WORDS
_nltk_word_tokenize = None

_model_lock = threading.Lock()
_model_cache = {}


def _ensure_nltk():
    global _nltk_loaded, _stop_words, _nltk_word_tokenize
    if _nltk_loaded:
        return
    with _nltk_lock:
        if _nltk_loaded:
            return
        try:
            from nltk.corpus import stopwords
            from nltk.tokenize import word_tokenize

            words = frozenset(stopwords.words('english'))
            # Force punkt/punkt_tab to load so a missing corpus falls back cleanly.
            word_tokenize('warm up check')
            _stop_words = words
            _nltk_word_tokenize = word_tokenize
        except Exception:
            _stop_words = _FALLBACK_STOP_WORDS
            _nltk_word_tokenize = None
        _nltk_loaded = True


def preprocess_text(value):
    if not isinstance(value, str):
        return ''
    _ensure_nltk()
    text = value.lower()
    if _nltk_word_tokenize is not None:
        try:
            tokens = _nltk_word_tokenize(text)
        except Exception:
            tokens = re.findall(r'[a-z0-9]+', text)
    else:
        tokens = re.findall(r'[a-z0-9]+', text)
    return ' '.join(token for token in tokens if token.isalnum() and token not in _stop_words)


def _load_model():
    """Return (vectorizer, features, categories) cached by dataset mtime."""
    stat = DATASET_PATH.stat()
    cache_key = str(DATASET_PATH)
    with _model_lock:
        cached = _model_cache.get(cache_key)
        if cached is not None and cached[0] == stat.st_mtime_ns:
            return cached[1], cached[2], cached[3]

        data = pd.read_csv(DATASET_PATH)
        if not {'clean_description', 'category'}.issubset(data.columns) or data.empty:
            raise ValueError('The category dataset is invalid or empty.')

        vectorizer = TfidfVectorizer()
        features = vectorizer.fit_transform(data['clean_description'].fillna('').astype(str))
        categories = data['category'].astype(str).tolist()
        _model_cache[cache_key] = (stat.st_mtime_ns, vectorizer, features, categories)
        return vectorizer, features, categories


def predict_category(description):
    """Return the closest category for a description, or raise ValueError."""
    if (
        not isinstance(description, str)
        or not description.strip()
        or len(description) > MAX_DESCRIPTION_LENGTH
    ):
        raise ValueError('Provide a description between 1 and 500 characters.')

    vectorizer, features, categories = _load_model()
    user_vector = vectorizer.transform([preprocess_text(description)])
    similarities = cosine_similarity(user_vector, features)
    closest_index = int(similarities.argmax())
    return categories[closest_index]


def append_training_row(description, category):
    """Append a validated row to the dataset atomically, or raise ValueError."""
    if not isinstance(description, str) or not description.strip() or len(description) > MAX_DESCRIPTION_LENGTH:
        raise ValueError('Description must contain 1 to 500 characters.')
    if not isinstance(category, str) or not category.strip() or len(category) > MAX_CATEGORY_LENGTH:
        raise ValueError('Category must contain 1 to 100 characters.')

    with _model_lock:
        data = pd.read_csv(DATASET_PATH)
        if not {'description', 'category', 'clean_description'}.issubset(data.columns):
            raise ValueError('Dataset schema is invalid.')
        row = {
            'description': description.strip(),
            'category': category.strip(),
            'clean_description': preprocess_text(description),
        }
        data = pd.concat([data, pd.DataFrame([row])], ignore_index=True)

        # Write to a temporary file in the same directory and swap atomically so
        # a failed write can never leave a truncated dataset behind.
        fd, tmp_path = tempfile.mkstemp(prefix='.dataset-', suffix='.csv', dir=str(DATASET_PATH.parent))
        os.close(fd)
        try:
            data.to_csv(tmp_path, index=False)
            os.replace(tmp_path, DATASET_PATH)
        finally:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
        _model_cache.pop(str(DATASET_PATH), None)
