
import re
from collections import Counter


def analyze_text(text):
    words = text.split()

    sentences = [
        s.strip()
        for s in re.split(r"[.!?।]+", text)
        if s.strip()
    ]

    return {
        "words": len(words),
        "characters": len(text),
        "sentences": len(sentences)
    }


def summarize_text(text, max_sentences=3):

    sentences = [
        s.strip()
        for s in re.split(r"(?<=[.!?।])\s+", text)
        if s.strip()
    ]

    if len(sentences) <= max_sentences:
        return text

    stop_words = {
        "the", "is", "a", "an", "and", "of",
        "to", "in", "it", "for", "on", "with",
        "that", "this", "are", "was", "be"
    }

    words = re.findall(r"\w+", text.lower())

    frequencies = Counter(
        word for word in words
        if word not in stop_words
    )

    scores = {}

    for index, sentence in enumerate(sentences):

        sentence_words = re.findall(
            r"\w+", sentence.lower()
        )

        score = sum(
            frequencies[word]
            for word in sentence_words
        )

        scores[index] = score / max(
            len(sentence_words), 1
        )

    selected = sorted(
        scores,
        key=scores.get,
        reverse=True
    )[:max_sentences]

    selected.sort()

    return " ".join(
        sentences[index]
        for index in selected
    )
