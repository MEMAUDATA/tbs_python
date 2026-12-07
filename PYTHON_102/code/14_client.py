'''
Toulouse Business School MSc AIBA
Course: Python for Data Science
Author: Dr. Samia Drappeau - Updated by Dr. Nicolas Vannson
Version: v1.1
'''

# The server 14_server.py must be running in a first terminal.
# Write the client and run it in a second terminal.

# Tasks:
# Part 1 - Quick test
# 1. For each of these sentences, send a POST request to /predict
#    and print the sentence with the JSON response:
#        "I love this great course"
#        "I hate Mondays, so sad"
#        "This is not good"
#
# Part 2 - Evaluate the model on real tweets
# 2. Read the dataset with pandas and keep a random sample of 100 tweets
#    (random_state=42). Do not take the first 100 rows: a CSV can be sorted
#    by target, and the sample would not be representative.
# 3. For each tweet, send a POST request to /predict and store the
#    'sentiment' of the JSON response in a new column 'pred'.
# 4. Convert 'pred' to the dataset labels (positive -> 4, negative -> 0)
#    and compute the share of tweets where it equals 'target'.
# 5. Measure the average time per request in milliseconds.
# 6. Print: accuracy and average time.

# Hints:
# - The server runs at http://127.0.0.1:5001
# - requests.post(url, json={"text": ...}) and response.json()
# - pd.read_csv(PATH).sample(100, random_state=42)
# - time.perf_counter() before and after the loop

# Expected output (values are approximate, they depend on the tweets):
# I love this great course -> {'score': 0.99, 'sentiment': 'positive'}
# I hate Mondays, so sad -> {'score': -0.99, 'sentiment': 'negative'}
# This is not good -> {'score': -0.99, 'sentiment': 'negative'}
# accuracy = 0.xx, average time = xx ms

# Bonus:
# - Print 3 tweets where the model is wrong. Do you agree with the model
#   or with the target?
# - Send all 100 tweets in ONE request to /predict_batch instead of 100
#   requests to /predict. What does it change for the total time?

import time

import pandas as pd
import requests

URL = "http://127.0.0.1:5001/predict"
PATH = "tweet-sentiment-withDay.csv"  # adapt the path if needed
