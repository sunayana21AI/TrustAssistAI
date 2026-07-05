from transformers import pipeline

classifier = pipeline(
    "text-classification",
    model="models/scam_detector",
    tokenizer="models/scam_detector"
)


def predict_scam(text):

    result = classifier(text)[0]

    print(result)   # <-- Temporary debugging

    label = result["label"]
    confidence = result["score"] * 100

    if label == "LABEL_1":
        status = "🚨 Scam Detected"
        threat_score = confidence
    else:
        status = "✅ Safe Message"
        threat_score = 100 - confidence

    return status, round(threat_score, 2)