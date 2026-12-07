"""
Author: Dr. Nicolas Vannson
"""
import pandas as pd
import sqlalchemy as sa

# check csv
df = pd.read_csv("tweet-sentiment-withDay.csv")
print(f"shape : {df.shape}")
df.info()
print(f"column names: {df.columns.tolist()}")
print(f"descr : \n{df.describe()}")
print(f" first rows : {df.head()}")

# check database
engine = sa.create_engine("sqlite:///tweet-sentiment-withDay.db")
df = pd.read_sql("SELECT * FROM tweets", con=engine)
print("======= db =======")
print(f"shape : {df.shape}")
df.info()
print(f"column names: {df.columns.tolist()}")
print(f"descr : \n{df.describe()}")
print(f" first rows : {df.head()}")