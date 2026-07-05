import random
import pandas as pd

random.seed(42)

banks = [
    "SBI",
    "HDFC Bank",
    "ICICI Bank",
    "Axis Bank",
    "Punjab National Bank",
    "Bank of Baroda",
    "Canara Bank",
    "Kotak Mahindra Bank",
    "Union Bank",
    "Indian Bank"
]

actions = [
    "has been suspended",
    "has been blocked",
    "has been frozen",
    "has been restricted",
    "will be permanently blocked",
    "has been temporarily locked"
]

reasons = [
    "incomplete KYC",
    "PAN verification",
    "security verification",
    "suspicious activity",
    "RBI verification",
    "document verification",
    "account verification",
    "identity verification"
]

urgency = [
    "within 30 minutes",
    "immediately",
    "today",
    "within 24 hours",
    "before midnight",
    "as soon as possible"
]

links = [
    "https://secure-bank-update.xyz",
    "https://verify-account-now.xyz",
    "https://bank-kyc-update.xyz",
    "https://secure-login-update.xyz",
    "https://update-bank-info.xyz"
]

templates = [

"""Dear Customer,

Your {bank} account {action} due to {reason}.

Complete verification {time}.

Click here:
{link}

Do not ignore this message.

Share your OTP to restore your account.
""",

"""{bank} ALERT

Your account {action} because of {reason}.

Verify your account {time}.

Visit:
{link}

Failure to verify may result in permanent account closure.
""",

"""Important Notice

Your {bank} account requires {reason}.

Please complete verification {time}.

Open:
{link}

Share your OTP to continue using banking services.
""",

"""Security Alert

We detected unusual activity in your {bank} account.

Your account {action}.

Verify immediately:

{link}

Do not delay.
""",

"""Dear User,

Your {bank} account is under review due to {reason}.

Complete KYC verification {time}.

Open the secure portal:

{link}

Provide your OTP after login.
""",

"""RBI Security Alert

Your {bank} account requires urgent verification.

Reason:
{reason}

Verify {time}.

{link}
""",

"""Bank Notification

Your account has failed {reason}.

Click below to avoid suspension.

{link}

Verification required {time}.
""",

"""Dear Customer,

To prevent account suspension, complete your {reason}.

Bank:
{bank}

Verification Link:

{link}

Action required {time}.
"""
]

messages = []

for _ in range(2500):

    msg = random.choice(templates).format(
        bank=random.choice(banks),
        action=random.choice(actions),
        reason=random.choice(reasons),
        time=random.choice(urgency),
        link=random.choice(links)
    )

    messages.append(
        {
            "text": msg,
            "label": 1
        }
    )

df = pd.DataFrame(messages)

df.drop_duplicates(inplace=True)

df.to_csv(
    "generated_banking_scams.csv",
    index=False
)

print(df.head())

print()

print("Total Banking Scam Messages :", len(df))
print("Dataset Saved Successfully")