def local_model(text):
    text = text.lower()

    score = 0

    scam_keywords = [
        "otp", "bank", "urgent", "fee", "click", "payment",
        "lottery", "won", "verify", "account", "blocked", "link"
    ]

    job_keywords = [
        "job", "internship", "salary", "offer", "hiring"
    ]

    for w in scam_keywords:
        if w in text:
            score += 12

    for w in job_keywords:
        if w in text:
            score += 8

    if "http" in text or "www" in text:
        score += 15

    score = min(score, 100)

    return score, "LOCAL"


def generate_explanation(score):
    if score > 70:
        return "High risk detected due to scam-like patterns such as urgency, payment request, or suspicious links."
    elif score > 40:
        return "Moderate risk detected. Verify sender before trusting."
    else:
        return "Low risk detected. Message appears relatively safe."


def hybrid_analyze(text, use_api=False):

    local_score, _ = local_model(text)

    if use_api:
        api_score = 80  # placeholder for Gemini/OpenAI
        final_score = int((local_score * 0.4) + (api_score * 0.6))
        source = "HYBRID(API+LOCAL)"
    else:
        final_score = local_score
        source = "LOCAL"

    if final_score > 70:
        label = "HIGH RISK"
    elif final_score > 40:
        label = "MEDIUM RISK"
    else:
        label = "LOW RISK"

    return {
        "score": final_score,
        "label": label,
        "source": source,
        "explanation": generate_explanation(final_score)
    }