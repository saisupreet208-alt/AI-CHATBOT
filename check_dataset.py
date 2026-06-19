import pandas as pd

data = pd.read_csv("dataset.csv", on_bad_lines="skip")

print("Total rows:", len(data))

print(data[data["question"].str.contains("admission", case=False, na=False)])