from transformers import pipeline


classifier = pipeline(
    "text-classification",
    model="models/scam_detector",
    tokenizer="models/scam_detector"
)


messages = [
    "Your bank account will be blocked. Share OTP immediately",
    "Let's meet tomorrow for lunch"
]


for msg in messages:

    result = classifier(msg)[0]

    print("\nMessage:")
    print(msg)

    print("Prediction:")
    print(result)