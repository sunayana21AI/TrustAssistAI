import csv
import os
from datetime import datetime


FILE_NAME = "analysis_history.csv"


def save_history(message, category, score, status):

    file_exists = os.path.isfile(FILE_NAME)

    with open(FILE_NAME, "a", newline="", encoding="utf-8") as f:

        writer = csv.writer(f)

        if not file_exists:

            writer.writerow([
                "Time",
                "Message",
                "Category",
                "Risk",
                "Status"
            ])

        writer.writerow([
            datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
            message[:100],
            category,
            score,
            status
        ])