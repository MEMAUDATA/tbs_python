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

# Make a pretty app.
# Based on 07_my_app.py
# add a title, a header and a subheader at the top of main():
# - title:     "Advanced Python for Data Science"   (st.title)
# - header:    "My First app"                       (st.header)
# - subheader: "A tweet sentiment analysis"         (st.subheader)
# They replace st.write("My first app: Tweet sentiment!").


@st.cache_data
def load_data():
    # COPY from 07_my_app.py
    # YOUR CODE HERE (remove "pass")
    pass


def get_users(data):
    # COPY from 07_my_app.py
    # YOUR CODE HERE (remove "pass")
    pass


def get_timeline(data):
    # COPY from 07_my_app.py
    # YOUR CODE HERE (remove "pass")
    pass


def create_plot(timeline, user):
    # COPY from 07_my_app.py
    # YOUR CODE HERE (remove "pass")
    pass


def main():
    """Streamlit main function"""
    # Remove st.write("My first app: Tweet sentiment!") and add the title,
    # the header and the subheader instead,
    # then COPY the rest of the body of main() from 07_my_app.py
    # YOUR CODE HERE (remove "pass")
    pass


if __name__ == '__main__':
    main()
