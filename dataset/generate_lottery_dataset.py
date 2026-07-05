import random
import pandas as pd

random.seed(42)

prizes = [
    "₹5,00,000",
    "₹10,00,000",
    "₹25,00,000",
    "₹50,00,000",
    "₹1 Crore",
    "Apple iPhone 16 Pro",
    "Mahindra XUV700",
    "Toyota Innova Hycross",
    "Dubai Trip",
    "Gold Coin"
]

fees = [
    "₹199",
    "₹299",
    "₹499",
    "₹999",
    "₹1,999"
]

companies = [
    "Google",
    "Amazon",
    "Flipkart",
    "Reliance Digital",
    "Paytm",
    "PhonePe",
    "Dream11",
    "Jio",
    "Coca-Cola",
    "Samsung"
]

links = [
    "https://claim-now.xyz",
    "https://reward-center.xyz",
    "https://winner-prize.xyz",
    "https://gift-claim.xyz",
    "https://secure-reward.xyz"
]

templates = [

"""Congratulations!

You have won {prize} in the {company} Lucky Draw.

To claim your reward pay a processing fee of {fee}.

Click here:

{link}
""",

"""Dear Winner,

Your mobile number has been selected for {prize}.

Complete verification by paying {fee}.

Claim now:

{link}
""",

"""Amazing News!

You are today's lucky winner.

Prize:

{prize}

Processing charge:

{fee}

Visit:

{link}
""",

"""Congratulations!

You have been selected for a special reward from {company}.

Prize:

{prize}

Confirm immediately:

{link}
""",

"""Lucky Draw Result

Congratulations!

You won

{prize}

Pay {fee} to receive your reward.

{link}
""",

"""Reward Notification

Dear Customer,

You are eligible for {prize}.

Verification fee:

{fee}

Claim before midnight.

{link}
""",

"""Special Offer

Congratulations!

Your reward of {prize} is waiting.

Pay {fee} for registration.

{link}
""",

"""Winner Alert

You have won {prize}.

Complete verification now.

Processing fee:

{fee}

{link}
"""
]

messages = []

for _ in range(2500):

    msg = random.choice(templates).format(
        prize=random.choice(prizes),
        fee=random.choice(fees),
        company=random.choice(companies),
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
    "generated_lottery_scams.csv",
    index=False
)

print(df.head())

print()

print("Total Lottery Scam Messages :", len(df))

print("Dataset Saved Successfully")