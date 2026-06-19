from flask import Flask, render_template, request, jsonify
import joblib
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

data = joblib.load("chatbot_model.pkl")

vectorizer = data["vectorizer"]
question_vectors = data["question_vectors"]
answers = data["answers"]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get_response", methods=["POST"])
def get_response():

    user_message = request.json["message"]

    user_vector = vectorizer.transform([user_message])

    similarities = cosine_similarity(
        user_vector,
        question_vectors
    )[0]

    best_match_index = similarities.argmax()

    confidence = similarities[best_match_index]

    print("Question:", user_message)
    print("Confidence:", confidence)

    if confidence < 0.70:
        response = "Sorry, I don't have information about that query."
    else:
        response = answers[best_match_index]

    return jsonify({
        "response": response
    })

if __name__ == "__main__":
    app.run(debug=True)