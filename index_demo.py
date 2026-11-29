from pymongo import MongoClient
col = MongoClient()["netflix_db"]["titles"]
col.drop_indexes()

def stats():
    s = col.find({"release_year": 2018}).explain()["executionStats"]
    return s["totalDocsExamined"], s["executionTimeMillis"]

print("Before index (docs examined, ms):", stats())
col.create_index("release_year")
print("After index  (docs examined, ms):", stats())
