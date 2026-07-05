import random
import string
import pandas as pd

random.seed(42)

companies = [
    "Shadowfax",
    "Blue Dart",
    "DTDC",
    "Delhivery",
    "Ekart",
    "XpressBees",
    "Amazon Logistics",
    "Ecom Express"
]

fees = [
    "₹49",
    "₹79",
    "₹99",
    "₹149",
    "₹199"
]

links = [
    "https://track-now.xyz",
    "https://delivery-update.xyz",
    "https://parcel-verify.xyz",
    "https://courier-track.xyz",
    "https://secure-delivery.xyz"
]

templates = [

"""Dear Customer,

Your parcel could not be delivered.

Tracking ID: {tracking}

Pay a delivery fee of {fee}.

Track your parcel:

{link}
""",

"""Delivery Alert

Your package is waiting.

Courier: {company}

Tracking Number: {tracking}

Pay {fee} to reschedule delivery.

{link}
""",

"""Important Notice

Your parcel has arrived at the nearest warehouse.

Tracking ID: {tracking}

Complete payment of {fee}.

Click:

{link}
""",

"""Your {company} parcel requires address verification.

Tracking ID:

{tracking}

Verify immediately:

{link}
""",

"""Dear Customer,

Your package has been placed on hold.

Tracking Number:

{tracking}

Pay {fee} to release your shipment.

{link}
""",

"""Courier Notification

Delivery attempt failed.

Company:

{company}

Tracking:

{tracking}

Update your address:

{link}
""",

"""Package Delivery

Your parcel will be returned if not confirmed.

Tracking ID:

{tracking}

Verify now:

{link}
""",

"""Delivery Update

Your shipment has reached your city.

Tracking Number:

{tracking}

Pay COD charge {fee}.

{link}
"""
]


def tracking_id():

    letters = ''.join(random.choices(string.ascii_uppercase, k=3))

    numbers = ''.join(random.choices(string.digits, k=9))

    end = ''.join(random.choices(string.ascii_uppercase, k=2))

    return letters + numbers + end


messages = []

for _ in range(2500):

    msg = random.choice(templates).format(
        company=random.choice(companies),
        tracking=tracking_id(),
        fee=random.choice(fees),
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
    "generated_delivery_scams.csv",
    index=False
)

print(df.head())

print()

print("Total Delivery Scam Messages :", len(df))

print("Dataset Saved Successfully")