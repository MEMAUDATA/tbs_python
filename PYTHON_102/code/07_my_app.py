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

# Based on 06_my_app.py
# move the plotting code into two new external functions:
# 1. get_timeline(data): takes a DataFrame of tweets and returns
#    a DataFrame with the number of tweets per day
#    (columns "day_utc" and "n_tweets").
# 2. create_plot(timeline, user): takes the timeline DataFrame and the selected
#    user, creates the figure with Figure() and fig.subplots(), draws the
#    plot and displays it with st.pyplot(fig).
#    Use `user` in the title of the plot.
# 3. In main(), once the if / else condition on selected_user is done
#    (it gives you df_selected), call:
#    - get_timeline(df_selected) and store the result in df_timeline
#    - create_plot(df_timeline, selected_user)
#    Call them only once, outside the if / else condition.


@st.cache_data
def load_data():
    # COPY from 06_my_app.py
    # YOUR CODE HERE (remove "pass")
    pass


def get_users(data):
    # COPY from 06_my_app.py
    # YOUR CODE HERE (remove "pass")
    pass


def get_timeline(data):
    # NEW
    # YOUR CODE HERE (remove "pass")
    pass


def create_plot(timeline, user):
    # NEW
    # YOUR CODE HERE (remove "pass")
    pass


def main():
    """Streamlit main function"""
    # COPY the body of main() from 06_my_app.py,
    # then REPLACE the plotting code by the calls described above
    # YOUR CODE HERE (remove "pass")
    pass


if __name__ == '__main__':
    main()
