'''
Toulouse Business School MSc AIBA
Course: Python for Data Science
Author: Dr. Samia Drappeau - Updated by Dr. Nicolas Vannson
Version: v1.1
'''

import pandas as pd
import streamlit as st

# Based on 03_my_app.py 
# 1. Add a get_users(data) function that takes the DataFrame as input
#    and returns the unique users as a list (use the .unique() method).
#    Hint: .unique() returns a NumPy array, convert it to a list
#    (for instance with sorted()).
# 2. In main(), add:
#    - users_list: the string 'All' followed by all the users
#    - selected_user: use st.selectbox with users_list
#    - st.write(f"You selected {selected_user}")


def load_data():
    # COPY from 03_my_app.py
    # YOUR CODE HERE (remove "pass")
    pass


def get_users(data):
    # NEW
    # YOUR CODE HERE (remove "pass")
    pass


def main():
    """Streamlit main function"""
    # COPY the body of main() from 03_my_app.py, then ADD (see above)
    # YOUR CODE HERE (remove "pass")
    pass


if __name__ == '__main__':
    main()
