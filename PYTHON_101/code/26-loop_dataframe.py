'''
Toulouse Business School MSc AIBA
Course: Python for Data Science
Author: Dr. Samia Drappeau - Updated by Dr. Nicolas Vannson
Version: v1.1
'''

"""
EXERCISE 1
---
- Write a for loop that iterates over the rows of cars and, on each iteration, performs two print() calls: one to print out the row label and one to print out all of the row's contents.
"""
# Given: cars data (cars.csv must be in the same folder as this script)
import pandas as pd
cars = pd.read_csv('cars.csv', index_col=0)

# Iterate over rows of cars


"""
EXERCISE 2
---
- Using the iterators lab and row, write a for loop such that the first iteration prints out "US: 809", the second iteration "AUS: 731", and so on.
- The output should be in the form "country: cars_per_cap". Make sure to print out this exact string (with the correct spacing).
    - You can use str() to convert your integer data to a string so that you can print it in conjunction with the country label.
"""
# Adapt for loop


"""
EXERCISE 3
---
- Use a for loop to add a new column, named COUNTRY, that contains an uppercase version of the country names in the "country" column. You can use the string method upper() for this.
- To see if your code worked, print out cars. Don't indent this code, so that it's not part of the for loop.
"""
# Code for loop that adds COUNTRY column


# Print cars


"""
EXERCISE 4
---
- Replace the for loop with a one-liner that uses .apply(str.upper). The call should give the same result: a column COUNTRY should be added to cars, containing an uppercase version of the country names.
    - Hint: call .apply(str.upper) on the column cars["country"].
- As usual, print out cars to check the result.
"""
# Use .apply(str.upper)


# Print cars