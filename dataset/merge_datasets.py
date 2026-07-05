import pandas as pd

print("Loading datasets...\n")

files = [

    "spam.csv",

    "generated_banking_scams.csv",

    "generated_upi_scams.csv",

    "generated_delivery_scams.csv",

    "generated_lottery_scams.csv",

    "generated_safe_messages.csv"

]

dfs = []

for file in files:

    print(f"Reading: {file}")

    if file == "spam.csv":

        df = pd.read_csv(file, encoding="cp1252")

        # Keep only required columns
        df = df[["v1", "v2"]]

        # Rename columns
        df.columns = ["label", "text"]

        # Convert labels
        df["label"] = df["label"].map({
            "ham": 0,
            "spam": 1
        })

    else:

        df = pd.read_csv(file)

    df = df[["text", "label"]]

    dfs.append(df)

    print(f"Loaded {len(df)} rows")


# -------------------------------------
# Merge
# -------------------------------------

final_df = pd.concat(dfs, ignore_index=True)



# -------------------------------------
# Remove Empty
# -------------------------------------

final_df.dropna(inplace=True)

final_df["text"] = final_df["text"].astype(str)

final_df["label"] = final_df["label"].astype(int)



# -------------------------------------
# Remove Duplicate Messages
# -------------------------------------

before = len(final_df)

final_df.drop_duplicates(subset=["text"], inplace=True)

after = len(final_df)

print("\nDuplicates Removed :", before - after)



# -------------------------------------
# Shuffle
# -------------------------------------

final_df = final_df.sample(

    frac=1,

    random_state=42

).reset_index(drop=True)



# -------------------------------------
# Statistics
# -------------------------------------

print("\nFinal Dataset Size :", len(final_df))

print("\nClass Distribution\n")

print(final_df["label"].value_counts())



print("\nPercentage\n")

print(

    round(

        final_df["label"].value_counts(normalize=True)*100,

        2

    )

)



# -------------------------------------
# Save
# -------------------------------------

final_df.to_csv(

    "final_dataset.csv",

    index=False

)

print("\nFinal Dataset Saved Successfully")