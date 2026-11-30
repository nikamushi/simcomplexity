"""Canonical TF-IDF and cosine analysis engine."""

from __future__ import annotations

import re
from itertools import combinations
from statistics import median, pstdev

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

TOKEN_PATTERN = r"o\s*\([^)]*\)|[a-z]+\d*|\d+"

VECTORIZER_CONFIG = {
    "tokenizer": None,
    "token_pattern": None,
    "lowercase": False,
    "ngram_range": (1, 2),
    "use_idf": True,
    "smooth_idf": True,
    "sublinear_tf": False,
    "norm": "l2",
    "min_df": 1,
}

GROUPS = tuple(
    (tipe, question)
    for tipe in ("A1", "A2")
    for question in ("Q1", "Q2", "Q3")
)


def custom_tokenizer(text: str) -> list[str]:
    text = str(text).lower()
    return re.findall(TOKEN_PATTERN, text)


def make_vectorizer() -> TfidfVectorizer:
    config = dict(VECTORIZER_CONFIG)
    config["tokenizer"] = custom_tokenizer
    return TfidfVectorizer(**config)


def analyze_group(documents: list[str], nims: list[str]) -> dict:
    if len(documents) < 2:
        return {
            "documents": len(documents),
            "pairs": [],
            "statistics": {
                "count": 0,
                "minimum": None,
                "maximum": None,
                "average": None,
                "median": None,
                "standard_deviation": None,
            },
        }

    matrix = make_vectorizer().fit_transform(documents)
    similarity = cosine_similarity(matrix)

    pairs = []
    for left, right in combinations(range(len(documents)), 2):
        score = float(similarity[left, right])
        pairs.append(
            {
                "pair_id": f"{nims[left]}__{nims[right]}",
                "nim_left": nims[left],
                "nim_right": nims[right],
                "similarity": score,
            }
        )

    pairs.sort(key=lambda item: item["similarity"], reverse=True)
    scores = [item["similarity"] for item in pairs]

    return {
        "documents": len(documents),
        "pairs": pairs,
        "statistics": {
            "count": len(scores),
            "minimum": float(np.min(scores)) if scores else None,
            "maximum": float(np.max(scores)) if scores else None,
            "average": float(np.mean(scores)) if scores else None,
            "median": float(median(scores)) if scores else None,
            "standard_deviation": float(pstdev(scores)) if scores else None,
        },
    }
