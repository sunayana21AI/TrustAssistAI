import random
import pandas as pd

random.seed(42)

apps = [
    "PhonePe",
    "Google Pay",
    "Paytm",
    "BHIM UPI",
    "Amazon Pay",
    "WhatsApp Pay"
]

problems = [
    "UPI verification",
    "KYC verification",
    "security update",
    "wallet verification",
    "failed verification",
    "account validation",
    "identity verification",
    "payment verification"
]

actions = [
    "has been suspended",
    "has been blocked",
    "will be permanently blocked",
    "has been frozen",
    "requires immediate verification"
]

time_limits = [
    "within 15 minutes",
    "within 30 minutes",
    "today",
    "immediately",
    "within 24 hours"
]

links = [
    "https://upi-secure.xyz",
    "https://verify-upi.xyz",
    "https://secure-payment.xyz",
    "https://upi-update.xyz",
    "https://payment-verify.xyz"
]

templates = [

"""Dear Customer,

Your {app} account {action} due to {problem}.

Verify {time}.

Click:
{link}

Share your UPI PIN to continue using your account.
""",

"""{app} Security Alert

We noticed unusual activity.

Complete {problem} {time}.

Visit:

{link}

Failure to verify will block your account.
""",

"""Payment Failed

Your {app} account requires {problem}.

Click below:

{link}

Enter your UPI PIN to verify your account.
""",

"""Important Notice

Your {app} wallet {action}.

Reason:

{problem}

Verify immediately:

{link}
""",

"""Dear User,

Your recent UPI transaction could not be completed.

Complete verification:

{link}

Provide your UPI PIN to continue.
""",

"""Security Warning

Your {app} account is under review.

Reason:

{problem}

Verify {time}.

{link}
""",

"""Payment Alert

Your UPI account has been temporarily restricted.

Complete verification:

{link}

Update your UPI PIN immediately.
""",

"""Dear Customer,

A suspicious transaction has been detected.

Verify your {app} account:

{link}

Verification required {time}.
"""
]

messages = []

for _ in range(2500):

    msg = random.choice(templates).format(
        app=random.choice(apps),
        action=random.choice(actions),
        problem=random.choice(problems),
        time=random.choice(time_limits),
        link=random.choice(links)
    )

    messages.append({
        "text": msg,
        "label": 1
    })

df = pd.DataFrame(messages)

df.drop_duplicates(inplace=True)

df.to_csv(
    "generated_upi_scams.csv",
    index=False
)

print(df.head())

print()

print("Total UPI Scam Messages :", len(df))

print("Dataset Saved Successfully")