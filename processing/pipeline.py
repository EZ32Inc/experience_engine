from core.models import Experience
from processing.summarizer import summarize
from processing.classifier import classify


def process_experience(exp: Experience) -> Experience:
    exp.summary = summarize(exp.raw)
    exp.tags = classify(exp.raw)
    return exp
