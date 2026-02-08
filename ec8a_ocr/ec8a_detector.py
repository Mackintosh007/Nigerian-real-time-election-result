REQUIRED_KEYWORDS = [
    "INDEPENDENT",
    "NATIONAL",
    "ELECTORAL",
    "COMMISSION",
    "EC8A"
]

def looks_like_ec8a(ocr_texts):
    joined = " ".join([t["text"].upper() for t in ocr_texts])

    score = 0
    for word in REQUIRED_KEYWORDS:
        if word in joined:
            score += 1

    return score >= 3
