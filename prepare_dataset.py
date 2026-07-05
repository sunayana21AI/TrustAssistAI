import pandas as pd


# Load datasets

email_df = pd.read_csv(
    "dataset/fraud_email.csv"
)


text_df = pd.read_csv(
    "dataset/fraud_text.csv"
)



# EMAIL PROCESSING

email_data = pd.DataFrame()


email_data["text"] = (
    email_df["subject"].fillna("")
    + " "
    +
    email_df["body"].fillna("")
)


email_data["label"] = email_df["label"]



# TEXT PROCESSING

text_data = pd.DataFrame()


text_data["text"] = text_df["text"].fillna("")


# Assuming text dataset is fraud/scam examples
# assign label 1

text_data["label"] = 1



# Combine both

final_dataset = pd.concat(

    [
        email_data,
        text_data
    ],

    ignore_index=True

)



# Remove empty rows

final_dataset = final_dataset[
    final_dataset["text"].str.strip() != ""
]



# Save

final_dataset.to_csv(

    "dataset/scam_messages.csv",

    index=False

)



print("Dataset created successfully")

print(final_dataset.head())

print(final_dataset["label"].value_counts())