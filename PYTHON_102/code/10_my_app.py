'''
Toulouse Business School MSc AIBA
Course: Python for Data Science
Author: Dr. Samia Drappeau - Updated by Dr. Nicolas Vannson
Version: v1.1
'''

import datetime
from matplotlib.figure import Figure
import pandas as pd
import seaborn as sns
import streamlit as st
import sqlalchemy as sa

# Based on 09_my_app.py
# Add a bar plot of the distribution of sentiments:
# 1. Add a function sentiment_distribution(data) that takes the DataFrame of
#    tweets and displays a bar plot of the number of tweets per sentiment.
#    - the column "target" contains 0 (negative) and 4 (positive):
#      use .map({0: "Negative", 4: "Positive"}) to get readable labels
#    - count the tweets per label with .value_counts()
#    - create the figure with Figure() and fig.subplots(), draw the bars with
#      sns.barplot(..., ax=ax), add the axis labels and a title,
#      then display the figure with st.pyplot(fig)
#    - do NOT modify the DataFrame received by the function
# 2. In main(), after the timeline plot, call sentiment_distribution(df_tweet)
#    (all the tweets, not only the tweets of the selected user).

# Hint:
# - .reindex(["Negative", "Positive"], fill_value=0) on the counts keeps the
#   order Negative / Positive, even if one of the two labels is missing.


@st.cache_data
def load_data():
    # COPY from 09_my_app.py
    # YOUR CODE HERE (remove "pass")
    pass


def get_users(data):
    # COPY from 09_my_app.py
    # YOUR CODE HERE (remove "pass")
    pass


def get_timeline(data):
    # COPY from 09_my_app.py
    # YOUR CODE HERE (remove "pass")
    pass


def create_plot(timeline, user):
    # COPY from 09_my_app.py
    # YOUR CODE HERE (remove "pass")
    pass


def sentiment_distribution(data):
    # NEW
    # YOUR CODE HERE (remove "pass")
    pass


def main():
    """Streamlit main function"""
    # COPY the body of main() from 09_my_app.py, then ADD (see above)
    # YOUR CODE HERE (remove "pass")
    pass


if __name__ == '__main__':
    main()
