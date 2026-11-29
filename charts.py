import pandas as pd
import matplotlib.pyplot as plt
from pymongo import MongoClient
col = MongoClient()["netflix_db"]["titles"]

def to_df(pipeline):
    return pd.DataFrame(list(col.aggregate(pipeline))).rename(columns={"_id": "name"})

# 1. Movies vs TV Shows
types = to_df([{"$group": {"_id": "$type", "count": {"$sum": 1}}}])
types.plot.pie(y="count", labels=types["name"], autopct="%1.0f%%", legend=False)
plt.title("Movies vs TV Shows"); plt.ylabel("")
plt.savefig("types.png"); plt.close()

# 2. Top 10 countries
countries = to_df([
    {"$match": {"country": {"$ne": None}}},
    {"$project": {"country": {"$split": ["$country", ", "]}}},
    {"$unwind": "$country"},
    {"$group": {"_id": "$country", "count": {"$sum": 1}}},
    {"$sort": {"count": -1}}, {"$limit": 10}])
countries.plot.barh(x="name", y="count", legend=False).invert_yaxis()
plt.title("Top 10 Countries"); plt.tight_layout()
plt.savefig("countries.png"); plt.close()

# 3. Titles by release year
years = to_df([
    {"$match": {"release_year": {"$gte": 2000}}},
    {"$group": {"_id": "$release_year", "count": {"$sum": 1}}},
    {"$sort": {"_id": 1}}])
years.plot(x="name", y="count", legend=False)
plt.title("Titles by Release Year (2000 onwards)")
plt.xlabel("Year"); plt.ylabel("Titles")
plt.savefig("years.png"); plt.close()

print("Saved: types.png, countries.png, years.png")
