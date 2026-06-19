import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer

data = pd.read_csv("dataset.csv", on_bad_lines="skip")

questions = data["question"].astype(str)
answers = data["answer"].astype(str)

vectorizer = TfidfVectorizer()

question_vectors = vectorizer.fit_transform(questions)

joblib.dump(
    {
        "vectorizer": vectorizer,
        "question_vectors": question_vectors,
        "questions": questions.tolist(),
        "answers": answers.tolist()
    },
    "chatbot_model.pkl"
)

print("Model trained successfully!")