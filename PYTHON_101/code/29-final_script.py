'''
Toulouse Business School MSc AIBA
Course: Python for Data Science
Author: Dr. Samia Drappeau - Updated by Dr. Nicolas Vannson
Version: v1.1
'''

"""
DESCRIPTION
---
You have written your first functions in the previous exercises. You have learned how to add parameters to a function definition, return one or several values with a tuple, and call the functions you have defined.

In this script, you bring all these concepts together and apply them to a simple data science problem: load a dataset and develop functionalities to extract simple insights from it.

In Exercise 1, you load a dataset into a DataFrame. The dataset contains Twitter data and you iterate over the entries of a column to build a dictionary in which the keys are the names of languages and the values are the number of tweets in the given language. The file tweets.csv must be in the same folder as this script.

In Exercise 2, you define a function with the functionality developed in Exercise 1, return the resulting dictionary from within the function, and call the function with the appropriate arguments.

Be aware that real Twitter data may contain profanity or other offensive content.
"""

"""
EXERCISE 1
---
- Import the file 'tweets.csv' using the pandas function read_csv(). Assign the resulting DataFrame to tweets_df.
- Complete the for loop by iterating over col, the 'lang' column of the DataFrame tweets_df.
- Complete the bodies of the if-else statements in the for loop: if the key is in the dictionary langs_count, add 1 to the value corresponding to this key in the dictionary, else add the key to langs_count and set the corresponding value to 1. Use the loop variable entry in your code.
"""
# Given: import pandas
import pandas as pd

# Import Twitter data as dataframe: tweets_df
tweets_df = ____

# Initialize an empty dictionary: langs_count
langs_count = {}

# Extract column from DataFrame: col
col = tweets_df['lang']

# Iterate over lang column in DataFrame
for entry in ____:

    # If the language is in langs_count, add 1
    if entry in langs_count.keys():
        ____
    # Else add the language to langs_count, set the value to 1
    else:
        ____

# Print the populated dictionary
print(langs_count)


"""
EXERCISE 2
---
- Define the function count_entries(), which has two parameters. The first parameter is df for the DataFrame and the second is col_name for the column name.
- Complete the bodies of the if-else statements in the for loop: if the key is in the dictionary langs_count, add 1 to its current value, else add the key to langs_count and set its value to 1. Use the loop variable entry in your code.
- Return the langs_count dictionary from inside the count_entries() function.
- Call the count_entries() function by passing to it tweets_df and the name of the column, 'lang'. Assign the result of the call to the variable result.
- Plot result as a bar plot: the languages (keys) on the x-axis and the counts (values) as bar heights.
    - Hint: plt.bar(list(result.keys()), list(result.values()), color='g').
"""
# Define count_entries()
def ____(____1, ____2):
    """Return a dictionary with counts of
    occurrences as value for each key."""

    # Initialize an empty dictionary: langs_count
    langs_count = {}

    # Extract column col_name from DataFrame: col
    col = df[col_name]

    # Iterate over the column in DataFrame
    for entry in col:

        # If the language is in langs_count, add 1
        if entry in langs_count.keys():
            ____
        # Else add the language to langs_count, set the value to 1
        else:
            ____

    # Return the langs_count dictionary


# Call count_entries(): result


# Print the result
print(result)


# Show the result in a bar plot
import matplotlib.pyplot as plt
plt.bar(____, ____, color='g')
plt.show()
plt.clf()