import re


# ----------------------------
# Suspicious Keywords
# ----------------------------

HIGH_RISK = [
    "otp",
    "verify",
    "kyc",
    "bank",
    "account",
    "credit card",
    "debit card",
    "password",
    "pin",
    "reward",
    "lottery",
    "winner",
    "gift",
    "urgent",
    "immediately",
    "click",
    "claim",
    "payment",
    "upi",
    "transaction",
    "refund"
]


LOW_RISK = [
    "delivery",
    "tracking",
    "shipment",
    "courier",
    "order",
    "cod",
    "invoice"
]

LEGIT_BRANDS = [
    "shadowfax",
    "amazon",
    "flipkart",
    "myntra",
    "ajio",
    "meesho",
    "delhivery",
    "bluedart",
    "dtdc",
    "xpressbees",
    "ekart",
    "india post",
    "ecom express",
    "zomato",
    "swiggy",
    "paytm",
    "phonepe",
    "google pay",
    "airtel",
    "jio",
    "vi",
    "irctc"
]
# ----------------------------
# Risk Engine
# ----------------------------

def analyze_message(text, ai_score):

    text_lower = text.lower()

    features = []

    score = ai_score


    # ---------------- URL ----------------

    urls = re.findall(r'https?://\S+|www\.\S+', text)

    if urls:
        features.append("🌐 URL Detected")
        score += 10


    # ---------------- Phone ----------------

    phones = re.findall(r'\b\d{10}\b', text)

    if phones:
        features.append("📞 Phone Number Found")


    # ---------------- Money ----------------

    if re.search(r'₹|\$|\d+\s?rs|\bcod\b', text_lower):
        features.append("💰 Payment Mentioned")


    # ---------------- High Risk Words ----------------

        EXPLANATIONS = {
       "otp": " The message requests or mentions an OTP, which scammers often misuse for account takeover.",
       "verify": " The sender is asking you to verify information, a common phishing tactic.",
       "kyc": " KYC verification is mentioned. Fraudsters frequently use fake KYC updates.",
       "bank": " The message claims to be related to a bank or financial institution.",
       "account": "Your account information is referenced, indicating possible phishing.",
       "credit card": "Credit card information is mentioned.",
       "debit card": " Debit card details are referenced.",
       "password": " The message refers to passwords or login credentials.",
       "pin": " PIN information is mentioned.",
       "reward": " A reward or prize is being offered.",
       "lottery": " Lottery-related messages are commonly used in scams.",
       "urgent": " Urgent language is used to pressure the recipient.",
       "immediately": " Immediate action is requested to create panic.",
       "click": " The message asks you to click a link.",
       "claim": " The sender asks you to claim a benefit or reward.",
       "payment": " Payment-related information is mentioned.",
       "upi": " UPI payment is referenced.",
       "transaction": " A financial transaction is mentioned.",
       "refund": " Refund-related content is present."
        }
        if word in text_lower:
          features.append(EXPLANATIONS[word])
          score += 5


    # ---------------- Delivery Words ----------------

    legit = 0

    for word in LOW_RISK:

        if word in text_lower:

            legit += 1


    # If many delivery words exist,
    # reduce false positives

    if legit >= 3:

        score -= 30

        features.append("📦 Legitimate Delivery Pattern")
    
    # ---------------- Trusted Brands ----------------

    for brand in LEGIT_BRANDS:

     if brand in text_lower:

        features.append(f"✅ Trusted Brand: {brand.title()}")

        score -= 45

        break


    # ---------------- Clamp ----------------

    score = max(0, min(100, score))


    # ---------------- Threat Level ----------------

    if score < 30:

        level = "🟢 LOW"

    elif score < 70:

        level = "🟡 MEDIUM"

    else:

        level = "🔴 HIGH"


    return level, score, features