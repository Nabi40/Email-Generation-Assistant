import re
import textstat


def normalize(text: str) -> str:
    return re.sub(r"[^a-z0-9 ]", "", text.lower())


def fact_recall_score(generated: str, facts: list[str]) -> float:
    """
    Metric 1: Fact Recall
    Logic:
    Checks how many required facts appear in the generated email.
    Score = matched facts / total facts.
    """
    generated_norm = normalize(generated)
    matched = 0

    for fact in facts:
        words = normalize(fact).split()
        important_words = [w for w in words if len(w) > 3]
        if not important_words:
            continue

        overlap = sum(1 for word in important_words if word in generated_norm)
        if overlap / len(important_words) >= 0.5:
            matched += 1

    return round(matched / len(facts), 2)


def tone_accuracy_score(generated: str, tone: str) -> float:
    """
    Metric 2: Tone Accuracy
    Logic:
    Uses tone-specific keyword signals.
    Also rewards professional email structure.
    """
    text = generated.lower()

    tone_keywords = {
        "formal": ["dear", "regards", "appreciate", "please"],
        "polite": ["please", "could", "thank", "appreciate"],
        "urgent": ["urgent", "today", "prompt", "important"],
        "empathetic": ["sorry", "apologize", "understand", "appreciate"],
        "professional": ["please", "regards", "schedule", "available"],
        "warm": ["thank", "enjoyed", "excited", "appreciate"],
        "clear": ["please note", "scheduled", "expected", "resume"],
        "respectful": ["dear", "grateful", "respectfully", "thank"],
        "positive": ["pleased", "successfully", "completed", "great"]
    }

    keywords = tone_keywords.get(tone.lower(), [])
    if not keywords:
        return 0.5

    hits = sum(1 for keyword in keywords if keyword in text)
    score = hits / len(keywords)

    if "subject:" in text:
        score += 0.15
    if "dear" in text:
        score += 0.15
    if "regards" in text or "sincerely" in text:
        score += 0.15

    return round(min(score, 1.0), 2)


def conciseness_fluency_score(generated: str) -> float:
    """
    Metric 3: Conciseness and Fluency
    Logic:
    Rewards emails between 60 and 180 words.
    Also uses readability score.
    """
    words = generated.split()
    word_count = len(words)

    if 60 <= word_count <= 180:
        length_score = 1.0
    elif word_count < 60:
        length_score = word_count / 60
    else:
        length_score = max(0.3, 180 / word_count)

    try:
        readability = textstat.flesch_reading_ease(generated)
        readability_score = max(0, min(readability / 100, 1))
    except Exception:
        readability_score = 0.5

    final_score = (length_score * 0.7) + (readability_score * 0.3)

    return round(final_score, 2)


def evaluate_email(generated: str, facts: list[str], tone: str) -> dict:
    fact_score = fact_recall_score(generated, facts)
    tone_score = tone_accuracy_score(generated, tone)
    fluency_score = conciseness_fluency_score(generated)

    overall = round((fact_score + tone_score + fluency_score) / 3, 2)

    return {
        "fact_recall": fact_score,
        "tone_accuracy": tone_score,
        "conciseness_fluency": fluency_score,
        "overall": overall
    }