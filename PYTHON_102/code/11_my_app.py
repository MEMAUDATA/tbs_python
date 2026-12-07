'''
Toulouse Business School MSc AIBA
Course: Python for Data Science
Author: Dr. Samia Drappeau - Updated by Dr. Nicolas Vannson
Version: v1.1
'''

import datetime
import pandas as pd
import seaborn as sns
import streamlit as st
import sqlalchemy as sa
from matplotlib.figure import Figure

# Make a beautiful app
# Based on 10_my_app.py: reorganize it into a fully functional and clear app.
# 1. COPY load_data, get_users, get_timeline from 10_my_app.py.
#    COPY create_plot from 09_my_app.py and sentiment_distribution from 10_my_app.py.
# 2. Create show_data(data): the user selection, the table and the timeline.
#    Use st.columns to display the table and the plot side by side.
# 3. Create data_analysis(data): it calls sentiment_distribution.
# 4. In main(): add a sidebar (st.sidebar.title) with a variable menu
#    (st.sidebar.selectbox) to choose between 'Show data' and 'Data analysis'.
#    Use an if/elif/else condition: the else contains  st.warning("Please choose a menu")


@st.cache_data
def load_data():
    """Load the data"""
    # YOUR CODE HERE (remove "pass")
    pass


def get_users(data):
    """Extract list of users from data"""
    # YOUR CODE HERE (remove "pass")
    pass


def get_timeline(data):
    """Create a timeline of number of tweets per day"""
    # YOUR CODE HERE (remove "pass")
    pass


def create_plot(timeline, user):
    """Plot the timeline of the selected user"""
    # YOUR CODE HERE (remove "pass")
    pass


def sentiment_distribution(data):
    """Plot the distribution of sentiments"""
    # YOUR CODE HERE (remove "pass")
    pass


def show_data(data):
    """Main function of menu item 'Show data'"""
    # YOUR CODE HERE (remove "pass")
    pass


def data_analysis(data):
    """Main function of menu item 'Data analysis'"""
    # YOUR CODE HERE (remove "pass")
    pass


def main():
    """Streamlit main function"""            
    st.set_page_config(page_title="Tweet sentiment", layout="wide")
    # title - header - subheader: COPY from 10_my_app.py
    # load_data: COPY from 10_my_app.py
    # YOUR CODE HERE (remove "pass")
    pass


if __name__ == '__main__':
    main()