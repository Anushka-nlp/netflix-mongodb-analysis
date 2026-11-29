import pandas as pd
from pymongo import MongoClient

df = pd.read_csv("netflix_titles.csv")
df = df.astype(object).where(df.notna(), None)

col = MongoClient("mongodb://localhost:27017")["netflix_db"]["titles"]
col.drop()
col.insert_many(df.to_dict("records"))
print("Inserted:", col.count_documents({}))
