'''
Toulouse Business School MSc AIBA
Course: Python for Data Science
Author: Dr. Samia Drappeau - Updated by Dr. Nicolas Vannson
Version: v1.1
'''

# In exercise 13, the server used a toy rule (counting positive and negative
# words). Here you replace it with a real pre-trained model from Hugging Face.
# Same route, same JSON in, same key "sentiment" in the JSON out.

# Setup (once, with internet access, BEFORE the session):
#     pip install transformers torch flask
# The first run downloads the model (about 270 MB). No account is needed.

# Tasks:
# 1. Start from 13_server.py: keep the Flask app and the /predict route,
#    remove the /hello route and the toy predict_sentiment function.
# 2. Load the model ONCE at startup (not inside the route), with:
#        pipeline("sentiment-analysis", model=MODEL)
# 3. In /predict, run the model on the text and keep the first result.
#    It looks like {'label': 'POSITIVE', 'score': 0.9998}.
# 4. Return {'score': <signed float>, 'sentiment': 'positive' or 'negative'}.
#    The score must be positive for POSITIVE and negative for NEGATIVE.
# 5. Add a second route POST /predict_batch (used by 14_my_app.py):
#    - it receives {"texts": ["...", "..."]}
#    - it returns {"results": [{'score': ..., 'sentiment': ...}, ...]},
#      one result per text, in the same order
#    - one single call to the model is enough: clf(texts, ...)
# 6. Start the server:  python 14_server.py
#    (the first start is slow: the model is downloaded and loaded)
#    Test it with 14_client.py.

# Hints:
# - clf(text, truncation=True) returns a list with one dict per text.
# - clf(texts, truncation=True, batch_size=32) accepts a list of texts.
# - out["label"] is "POSITIVE" or "NEGATIVE".
# - round(x, 4) keeps the output readable.
# - Write a small function to_response(out) used by BOTH routes.
# - Do not use debug=True: the reloader would load the model twice.

from flask import Flask, jsonify, request
from transformers import pipeline

MODEL = "distilbert/distilbert-base-uncased-finetuned-sst-2-english"

app = Flask(__name__)

# TODO 2: load the model once
clf = None


def to_response(out):
    # TODO 4: build {"score": <signed float>, "sentiment": "positive"/"negative"}
    # from out = {'label': 'POSITIVE', 'score': 0.9998}
    return {"score": 0.0, "sentiment": ""}


@app.post("/predict")
def predict():
    text = request.get_json()["text"]
    # TODO 3: run the model on text and return to_response(...) as JSON
    return jsonify(to_response({"label": "POSITIVE", "score": 0.0}))


# TODO 5: add the route POST /predict_batch


if __name__ == "__main__":
    app.run(port=5001)
