'''
Toulouse Business School MSc AIBA
Course: Python for Data Science
Author: Dr. Samia Drappeau - Updated by Dr. Nicolas Vannson
Version: v1.1
'''

"""
EXERCISE 1
---
- Write Python expressions, wrapped in a print() function, to check whether:
    - my_kitchen is bigger than 10 and smaller than 18.
    - my_kitchen is smaller than 14 or bigger than 17.
    - double the area of my_kitchen is smaller than triple the area of your_kitchen.
"""
# Given variables
my_kitchen = 18.0
your_kitchen = 14.0

# my_kitchen bigger than 10 and smaller than 18?


# my_kitchen smaller than 14 or bigger than 17?


# Double my_kitchen smaller than triple your_kitchen?


"""
EXERCISE 2
---
- Generate boolean arrays that answer the following questions. Use np.logical_or() and np.logical_and(): the Python keywords or and and do not work on NumPy arrays.
    - Which areas in my_house are greater than 18.5 or smaller than 10?
    - Which areas are smaller than 11 in both my_house and your_house? Make sure to wrap both commands in print() statement, so that you can inspect the output.
"""
# Given arrays
import numpy as np
my_house = np.array([18.0, 20.0, 10.75, 9.50])
your_house = np.array([14.0, 24.0, 14.25, 9.0])

# my_house greater than 18.5 or smaller than 10


# Both my_house and your_house smaller than 11