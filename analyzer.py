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

def generate_report(general, by_category):
    with open(REPORT_PATH, "w", encoding="utf-8") as file:
        file.write("RELATÓRIO DE VENDAS\n")
        file.write("=" * 18 + "\n\n")

        file.write(f"Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M')}\n\n")

        file.write("ANÁLISE GERAL\n")
        file.write(f"Total: {general['total']:.2f}\n")
        file.write(f"Média: {general['media']:.2f}\n")
        file.write(f"Maior venda: {general['maior']:.2f}\n")
        file.write(f"Menor venda: {general['menor']:.2f}\n\n")

        file.write("VENDAS POR CATEGORIA\n\n")

        for category, stats in by_category.items():
            file.write(f"{category}\n")
            file.write(f"  Total: {stats['total']:.2f}\n")
            file.write(f"  Média: {stats['media']:.2f}\n\n")



def main():
    data = load_data()

    general = analyze_values(data)
    by_category = analyze_by_category(data)

    generate_report(general, by_category)

    print("✅ Relatório gerado com sucesso: relatorio.txt")


if __name__ == "__main__":
    main()
