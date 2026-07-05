def detect_category(text):
    
    text = text.lower()

    categories = {

        "🏦 Banking Scam": [
            "bank",
            "account",
            "debit",
            "credit card",
            "atm",
            "ifsc",
            "balance"
        ],

        "🔐 OTP Scam": [
            "otp",
            "verification code",
            "verify otp",
            "one time password"
        ],

        "💳 UPI / Payment Scam": [
            "upi",
            "payment",
            "paytm",
            "phonepe",
            "gpay",
            "refund",
            "transaction"
        ],

        "📦 Delivery Scam": [
            "delivery",
            "tracking",
            "shipment",
            "courier",
            "parcel",
            "order",
            "cod"
        ],

        "🎁 Lottery / Reward Scam": [
            "winner",
            "won",
            "lottery",
            "gift",
            "reward",
            "claim prize"
        ],

        "📧 Email Phishing": [
            "click",
            "login",
            "password",
            "update account",
            "verify",
            "reset"
        ]

    }

    for category, words in categories.items():

        for word in words:

            if word in text:

                return category

    return "✅ Safe Message"