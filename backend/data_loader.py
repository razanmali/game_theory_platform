import pandas as pd


def load_csv(file):
    df = pd.read_csv(file)

    df.columns = [c.lower() for c in df.columns]

    if "price" not in df:
        df["price"] = 100

    if "demand" not in df:
        df["demand"] = 1000 / df["price"]

    if "category" not in df:
        df["category"] = "Общее"

    if "product" not in df:
        df["product"] = "Товар"

    if "region" not in df:
        df["region"] = "Россия"

    if "year" not in df:
        df["year"] = 2022

    return df[["category", "product", "region", "price", "demand", "year"]]