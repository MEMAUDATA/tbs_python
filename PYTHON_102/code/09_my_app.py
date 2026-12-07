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

# Based on 08_my_app.py
# Instead of loading a .csv file, read the SQLite database
# tweet-sentiment-withDay.db (adapt the path if needed).
# 1. Import sqlalchemy (as sa).
# 2. Only load_data() changes: the other functions are copied from 08_my_app.py.
#    In load_data():
#    - create the engine with sa.create_engine
#      (the SQLite URL looks like "sqlite:///path/to/file.db")
#    - the SQL query is: "SELECT * FROM tweets"
#    - read the table with pd.read_sql(query, con=engine, index_col="id")
#      (the column "id" becomes the index of the DataFrame)
#    - convert the column "day_utc" to datetime (pd.to_datetime)
#    - return the tweets DataFrame


@st.cache_data
def load_data():
    # YOUR CODE HERE (remove "pass")
    pass


def get_users(data):
    # COPY from 08_my_app.py
    # YOUR CODE HERE (remove "pass")
    pass


def get_timeline(data):
    # COPY from 08_my_app.py
    # YOUR CODE HERE (remove "pass")
    pass


def create_plot(timeline, user):
    # COPY from 08_my_app.py
    # YOUR CODE HERE (remove "pass")
    pass


def main():
    """Streamlit main function"""
    # COPY the body of main() from 08_my_app.py
    # YOUR CODE HERE (remove "pass")
    pass


if __name__ == '__main__':
    main()
