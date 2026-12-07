"""
Author: Dr. Nicolas Vannson
"""
import pandas as pd
import sqlalchemy as sa

# 1. Read the full CSV and take 10k random rows
df = pd.read_csv("tweet-sentiment-withDay.csv")

# 3. Save as SQLite database
engine = sa.create_engine("sqlite:///tweet-sentiment-withDay.db")
df.to_sql("tweets", con=engine, index=False, if_exists="replace")

# 4. Check
print(sa.inspect(engine).get_table_names())    # ['tweets']
print(pd.read_sql("SELECT COUNT(*) AS n_rows FROM tweets", con=engine))