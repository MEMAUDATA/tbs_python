'''
Toulouse Business School MSc AIBA
Course: Python for Data Science
Author: Dr. Samia Drappeau - Updated by Dr. Nicolas Vannson
Version: v1.1
'''

# Based on 12_server.py
# 1. COPY 12_server.py, and import jsonify and request from flask as well.
# 2. Add a route "/hello/<name>" (GET) that returns the JSON
#    {"message": "Hello, <name>!"}   Hint: jsonify(message=...)
# 3. Add a route "/predict" (POST: methods=["POST"]) that:
#    - reads the text sent by the client: request.get_json()["text"]
#    - returns {"sentiment": ...} using predict_sentiment(text)

import re

POSITIVE_WORDS = {"love", "great", "good", "happy"}
NEGATIVE_WORDS = {"hate", "bad", "sad", "awful"}


def predict_sentiment(text):
    # PROVIDED: a toy rule that stands in for the ML model
    words = re.findall(r"[a-z']+", text.lower())
    score = sum(w in POSITIVE_WORDS for w in words) - sum(w in NEGATIVE_WORDS for w in words)
    return "positive" if score >= 0 else "negative"

# YOUR CODE HERE