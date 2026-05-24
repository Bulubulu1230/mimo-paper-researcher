"""Helper utilities for mimo-paper-researcher."""
import re
import json


def parse_citation(text: str) -> dict:
    """Extract structured citation info from text."""
    authors = re.findall(r'([A-Z][a-z]+(?:\s(?:&|and)\s[A-Z][a-z]+)*)', text)
    year = re.search(r'\((\d{4})\)', text)
    title = re.search(r'"([^"]+)"', text)
    return {
        "authors": authors[0] if authors else "Unknown",
        "year": year.group(1) if year else "n.d.",
        "title": title.group(1) if title else "Untitled"
    }


def detect_citation_style(text: str) -> str:
    """Auto-detect citation style from format."""
    if re.search(r'vol\.\s*\d+.*pp\.\s*\d+', text):
        return "IEEE"
    elif re.search(r'\d+\(\d+\)', text):
        return "APA"
    elif re.search(r'pp\.\s*\d+-\d+', text):
        return "MLA"
    return "APA"


def format_literature_review(review: dict) -> str:
    """Format literature review for display."""
    if isinstance(review, dict) and review.get("raw_response"):
        return review["raw_response"]
    if isinstance(review, str):
        return review
    return json.dumps(review, indent=2)


def extract_keywords(text: str) -> list:
    """Extract potential research keywords from text."""
    stopwords = {"the", "a", "an", "in", "on", "of", "for", "to", "and", "is", "are", "was"}
    words = re.findall(r'\b[a-zA-Z]{4,}\b', text.lower())
    freq = {}
    for w in words:
        if w not in stopwords:
            freq[w] = freq.get(w, 0) + 1
    return sorted(freq.keys(), key=lambda x: freq[x], reverse=True)[:10]
