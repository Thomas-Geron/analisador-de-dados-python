import csv
from collections import defaultdict
from statistics import mean
from datetime import datetime

FILE_PATH = "data/vendas.csv"
REPORT_PATH = "relatorio.txt"


def load_data():
    with open(FILE_PATH, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def analyze_values(data):
    values = [float(row["valor"]) for row in data]

    return {
        "total": sum(values),
        "media": mean(values),
        "maior": max(values),
        "menor": min(values)
    }


def analyze_by_category(data):
    categories = defaultdict(list)

    for row in data:
        categories[row["categoria"]].append(float(row["valor"]))

    return {
        cat: {
            "total": sum(vals),
            "media": mean(vals)
        }
        for cat, vals in categories.items()
    }