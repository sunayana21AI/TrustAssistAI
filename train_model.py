import pandas as pd
import torch

from datasets import Dataset

from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification,
    TrainingArguments,
    Trainer
)

from sklearn.model_selection import train_test_split



print("Loading Dataset...")


data = pd.read_csv(
    "dataset/final_dataset.csv"
)


data = data.dropna()



train, test = train_test_split(
    data,
    test_size=0.2,
    random_state=42
)



train_dataset = Dataset.from_pandas(train)

test_dataset = Dataset.from_pandas(test)



model_name = "distilbert-base-uncased"



tokenizer = AutoTokenizer.from_pretrained(
    model_name
)



def tokenize(batch):

    return tokenizer(

        batch["text"],

        padding="max_length",

        truncation=True,

        max_length=128

    )



train_dataset = train_dataset.map(
    tokenize,
    batched=True
)


test_dataset = test_dataset.map(
    tokenize,
    batched=True
)



model = AutoModelForSequenceClassification.from_pretrained(

    model_name,

    num_labels=2

)



# GPU use

device = "cuda" if torch.cuda.is_available() else "cpu"

print("Using device:", device)



model.to(device)



training_args = TrainingArguments(

    output_dir="./models/scam_detector",

    num_train_epochs=2,

    per_device_train_batch_size=8,

    per_device_eval_batch_size=8,

    learning_rate=2e-5,

    save_strategy="epoch",

    logging_steps=50

)



trainer = Trainer(

    model=model,

    args=training_args,

    train_dataset=train_dataset,

    eval_dataset=test_dataset

)



print("Training Started...")


trainer.train()



print("Saving Model...")


model.save_pretrained(
    "models/scam_detector"
)


tokenizer.save_pretrained(
    "models/scam_detector"
)


print("DONE ")