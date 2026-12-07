'''
Toulouse Business School MSc AIBA
Course: Python for Data Science
Author: Dr. Samia Drappeau - Updated by Dr. Nicolas Vannson
Version: v1.1
'''

import pandas as pd
import streamlit as st

# Based on 04_my_app.py
# 1. In main(), add an if / else condition on selected_user and store the
#    data to display in a variable called df_selected:
#    - if 'All' is selected: df_selected is the whole DataFrame
#      and you display its first 5 rows (.head())
#    - otherwise: df_selected contains only the rows of the selected user
#      and you display it
#    Do not forget to use st.write to display the result.
# 2. NOTE: load_data() is now decorated with @st.cache_data.
#    Streamlit keeps the result in memory, so the CSV is not reloaded
#    each time you interact with the app.


@st.cache_data
def load_data():
    # COPY from 04_my_app.py
    # YOUR CODE HERE (remove "pass")
    pass


def get_users(data):
    # COPY from 04_my_app.py
    # YOUR CODE HERE (remove "pass")
    pass


def main():
    """Streamlit main function"""
    # COPY the body of main() from 04_my_app.py, then ADD (see above)
    # YOUR CODE HERE (remove "pass")
    pass


if __name__ == '__main__':
    main()
