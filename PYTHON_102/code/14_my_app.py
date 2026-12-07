'''
Toulouse Business School MSc AIBA
Course: Python for Data Science
Author: Dr. Samia Drappeau - Updated by Dr. Nicolas Vannson
Version: v1.1
'''

# Final app: analyze YOUR OWN CSV file with the Hugging Face model
# served by 14_server.py.
# The server must be running in a first terminal:  python 14_server.py
# Run the app in a second terminal:  streamlit run 14_my_app.py

# Based on your previous Streamlit apps (the data now comes from an uploaded CSV file).
# 1. get_sentiments(texts, batch_size=32, progress=None):
#    - cut the list of texts into batches of batch_size texts
#    - for each batch, send a POST request to f"{URL}/predict_batch"
#      with {"texts": batch} and collect the "results" of the response
#    - if progress is not None, update it: progress.progress(a value between 0 and 1)
#    - return the list of all the results
# 2. analyze(data, column, progress=None): call get_sentiments on the texts of
#    the given column and return a COPY of data with two new columns,
#    'sentiment' and 'score'.
# 3. sentiment_distribution(data): bar chart of the number of texts per
#    predicted sentiment. Use the object API: Figure() and fig.subplots(),
#    and return the figure.
# 4. get_accuracy(data): if the file has a 'target' column (0 = negative,
#    4 = positive), return the share of rows where the prediction equals the
#    target. Otherwise return None.
# 5. In main():
#    - sidebar: st.sidebar.file_uploader (type="csv"). If no file is uploaded,
#      display st.info(...) and stop (return).
#    - read the file with pandas, then in the sidebar add a selectbox to
#      choose the text column and a number_input for the number of rows
#      to analyze (default 100)
#    - add an "Analyze" button in the sidebar. When clicked, call analyze on
#      the first rows, with a st.progress bar, and store the result in
#      st.session_state["result"]
#    - if the server is not running, display st.error(...) instead of crashing
#    - if a result exists: display the accuracy (st.metric) if it is
#      available, then the table and the plot side by side (st.columns),
#      then a st.download_button to download the results as a CSV file

# Hints:
# - range(0, len(texts), batch_size) gives the start of each batch
# - texts[i:i + batch_size] is one batch
# - A button is True only during the rerun that follows the click:
#   store the result in st.session_state, or it disappears at the next
#   interaction (for instance a click on the download button)
# - data[column].astype(str).tolist() gives a clean list of texts
# - requests.exceptions.RequestException covers all the network errors
# - Compare two columns with .to_numpy(), to avoid pandas index alignment
# - data["target"].map({0: "negative", 4: "positive"})
# - result.to_csv(index=False) gives the text of a CSV file

# Test it:
# - upload your tweets CSV: what is the accuracy?
# - upload any other CSV with a text column (reviews, comments...).

import pandas as pd
import requests
import streamlit as st
from matplotlib.figure import Figure

URL = "http://127.0.0.1:5001"


def get_sentiments(texts, batch_size=32, progress=None):
    """Send the texts to the server by batches and return the list of results."""
    # YOUR CODE HERE (remove "pass")
    pass


def analyze(data, column, progress=None):
    """Return a copy of data with the columns 'sentiment' and 'score'."""
    # YOUR CODE HERE (remove "pass")
    pass


def sentiment_distribution(data):
    """Bar chart of the number of texts per predicted sentiment."""
    # YOUR CODE HERE (remove "pass")
    pass


def get_accuracy(data):
    """Share of correct predictions if there is a 'target' column, else None."""
    # YOUR CODE HERE (remove "pass")
    pass


def main():
    """Streamlit main function"""
    st.set_page_config(page_title="Sentiment analysis", layout="wide")
    st.title("Sentiment analysis of a CSV file")
    # YOUR CODE HERE (remove "pass")
    pass


if __name__ == '__main__':
    main()
