import re


def message_statistics(text):

    stats = {}

    stats["Characters"] = len(text)

    stats["Words"] = len(text.split())

    stats["URLs"] = len(
        re.findall(r'https?://\S+|www\.\S+', text)
    )

    stats["Phone Numbers"] = len(
        re.findall(r'\b\d{10}\b', text)
    )

    stats["Emails"] = len(
        re.findall(r'[\w\.-]+@[\w\.-]+\.\w+', text)
    )

    stats["Currency"] = len(
        re.findall(r'₹|\$|rs|inr', text.lower())
    )

    stats["Numbers"] = len(
        re.findall(r'\d+', text)
    )

    return stats