"""Tests for PaperResearcherEngine."""
import pytest
from src.core.engine import PaperResearcherEngine
from src.utils.helpers import extract_keywords, detect_citation_style, parse_citation


def test_engine_init():
    engine = PaperResearcherEngine()
    assert engine.model == "MiMo-V2.5"
    assert "xiaomi.com" in engine.api_url


def test_extract_keywords():
    text = "Machine learning deep learning neural networks artificial intelligence"
    kw = extract_keywords(text)
    assert isinstance(kw, list)
    assert len(kw) > 0


def test_detect_citation_style():
    assert detect_citation_style("Vol. 10, pp. 100-110") == "IEEE"
    assert detect_citation_style("12(3)") == "APA"
    assert detect_citation_style("pp. 45-67") == "MLA"


def test_parse_citation():
    result = parse_citation('Smith (2023). "Deep Learning Advances". Journal of AI.')
    assert result["year"] == "2023"
    assert result["title"] == "Deep Learning Advances"
