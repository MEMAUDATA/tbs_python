'''
Toulouse Business School MSc AIBA
Course: Python for Data Science
Author: Dr. Samia Drappeau - Updated by Dr. Nicolas Vannson
Version: v1.1
'''

# The server below is given. Do NOT modify it.

# --- 13_server.py ---
# (paste the 13_server.py code here)
# ---------------------

# It has two routes:
# - GET  /hello/<name>  returns {"message": "Hello, <name>!"}
# - POST /predict       receives {"text": "..."} and returns {"sentiment": "positive"} or {"sentiment": "negative"}

# Tasks:
# 1. Start the server in a first terminal:  python 13_server.py
# 2. Write 13_client.py and run it in a second terminal.
# 3. In 13_client.py, use the requests library to:
#    - send a GET request to /hello/Nico, then print the status code and the JSON response
#    - send a POST request to /predict for each of these two sentences,
#      then print the sentence and the predicted sentiment:
#        "I love this great course"
#        "I hate Mondays, so sad"

# Hints:
# - The server runs at http://127.0.0.1:5001
# - requests.get(url) and requests.post(url, json={...})
# - response.status_code and response.json()

# Expected output:
# 200 {'message': 'Hello, Nico!'}
# I love this great course -> {'sentiment': 'positive'}
# I hate Mondays, so sad -> {'sentiment': 'negative'}