from flask import Flask, render_template, request
import pickle
import string

app = Flask(__name__)

with open("model.pkl", "rb") as file:
    model = pickle.load(file)

with open("tfidf.pkl", "rb") as file:
    tfidf = pickle.load(file)

with open("encoder.pkl", "rb") as file:
    encoder = pickle.load(file)


def preprocess_text(text):

    text = text.lower()

    text = text.translate(
        str.maketrans('', '', string.punctuation)
    )

    text = " ".join(text.split())

    return text

@app.route("/", methods=["GET", "POST"])
def home():

    prediction = ""

    if request.method == "POST":

        user_text = request.form["ticket"]

        user_text = preprocess_text(user_text)

        vector = tfidf.transform([user_text])

        result = model.predict(vector)

        prediction = encoder.inverse_transform(result)[0]

    return render_template(
        "index.html",
        prediction=prediction
    )

if __name__ == "__main__":
    app.run(debug=True)