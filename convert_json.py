import json
import csv

with open("intents.json", "r", encoding="utf-8") as file:
    data = json.load(file)

with open("converted_dataset.csv", "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)

    writer.writerow(["question", "answer"])

    for intent in data["intents"]:
        answer = intent["responses"][0]

        for question in intent["text"]:
            writer.writerow([question, answer])

print("Dataset created successfully!")