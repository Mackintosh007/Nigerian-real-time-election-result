def clean_number(text):
    replacements = {
        "O": "0",
        "o": "0",
        "I": "1",
        "l": "1",
        "Z": "2",
        "S": "5",
        "B": "8"
    }

    for k, v in replacements.items():
        text = text.replace(k, v)

    digits = "".join(c for c in text if c.isdigit())

    if digits == "":
        return None

    return int(digits)
FIELD_LABELS = {
    "registered_voters": ["REGISTER", "VOTERS"],
    "accredited_voters": ["ACCREDITED"],
    "rejected_ballots": ["REJECTED"],
    "spoiled_ballots": ["SPOILED"],
    "valid_votes": ["VALID"],
}

def extract_totals(ocr_texts):
    results = {}

    for field, keys in FIELD_LABELS.items():
        for t in ocr_texts:
            text = t["text"].upper()

            if all(k in text for k in keys):
                # find nearest number to the right
                x_right = t["box"][1][0]

                nearest = None
                best_dist = 9999

                for other in ocr_texts:
                    num = clean_number(other["text"])
                    if num is None:
                        continue

                    x = other["box"][0][0]
                    dist = abs(x - x_right)

                    if dist < best_dist:
                        best_dist = dist
                        nearest = num

                results[field] = nearest

    return results
