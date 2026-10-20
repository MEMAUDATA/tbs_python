'''
Toulouse Business School MSc AIBA
Course: Python for Data Science
Author: Dr. Samia Drappeau - Updated by Dr. Nicolas Vannson
Version: v1.1
'''

"""
EXERCISE 1
---
- Finish the code that creates the client_savings list. Build the list so that it first contains the name of each saving as a string and then its value. In other words, add the strings "cash", "investment", "real_estate" and "bitcoin" at the appropriate locations.
- Print client_savings; is the printout informative?
"""

# Given savings variables
cash = 100
saving = 200
investment = 500
real_estate = 1000
bitcoin = 100000

# Complete the list of savings
client_savings = [cash, "saving", saving, investment, real_estate, bitcoin]

# Print client_savings


"""
EXERCISE 2
---
- Finish the list of lists so that it also contains the investment, real_estate and bitcoin data. Make sure you enter these in the order they are defined above!
- Print out portfolio; does this way of structuring your data make more sense?
- Print out the type of portfolio. Are you still dealing with a list?
"""
# Savings information as list of lists
portfolio = [
    ["cash", cash],
    ["saving", saving]
]

# Print out portfolio

# Print out the type of portfolio