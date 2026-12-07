'''
Toulouse Business School MSc AIBA
Course: Python for Data Science
Author: Dr. Samia Drappeau - Updated by Dr. Nicolas Vannson
Version: v1.1
'''

import pandas as pd
import streamlit as st

# Based on 05_my_app.py (duplicate the file and rename it 06_my_app.py):
# 1. Import seaborn (as sns), datetime and Figure (from matplotlib.figure).
#    (datetime is built into Python: no need to install it)
# 2. In load_data(): read the column "day_utc" as dates
#    (use parse_dates in pd.read_csv, or pd.to_datetime).
# 3. In main(), plot the number of tweets per day for the selected user
#    (all the tweets if 'All' is selected):
#    - create a variable df_timeline: number of tweets per day
#      Hint: .groupby("day_utc"), then .size(), then .reset_index(name="n_tweets")
#    - create the figure with: fig = Figure() and ax = fig.subplots()
#    - draw the points with sns.scatterplot(..., ax=ax)
#    - use ax.set_xlabel, ax.set_ylabel, ax.set_title and
#      ax.tick_params(axis="x", rotation=45)
#    - use ax.set_xlim to start one day before the first tweet and end one
#      day after the last one (use datetime.timedelta)
#    - display the figure with st.pyplot(fig)
#      (a Figure() is not tracked by pyplot: there is nothing to close)


@st.cache_data
def load_data():
    # COPY from 05_my_app.py, then MODIFY it (see above)
    # YOUR CODE HERE (remove "pass")
    pass


def get_users(data):
    # COPY from 05_my_app.py
    # YOUR CODE HERE (remove "pass")
    pass


def main():
    """Streamlit main function"""
    # COPY the body of main() from 05_my_app.py, then ADD (see above)
    # YOUR CODE HERE (remove "pass")
    pass


if __name__ == '__main__':
    main()
