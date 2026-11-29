from pymongo import MongoClient
col = MongoClient()["netflix_db"]["titles"]

def run(title, pipeline):
    print("\n==", title)
    for d in col.aggregate(pipeline):
        print(d)

run("Movies vs TV Shows", [
    {"$group": {"_id": "$type", "count": {"$sum": 1}}}])

run("Top 10 countries", [
    {"$match": {"country": {"$ne": None}}},
    {"$project": {"country": {"$split": ["$country", ", "]}}},
    {"$unwind": "$country"},
    {"$group": {"_id": "$country", "count": {"$sum": 1}}},
    {"$sort": {"count": -1}}, {"$limit": 10}])

run("Top 10 genres", [
    {"$project": {"g": {"$split": ["$listed_in", ", "]}}},
    {"$unwind": "$g"},
    {"$group": {"_id": "$g", "count": {"$sum": 1}}},
    {"$sort": {"count": -1}}, {"$limit": 10}])

run("Top 10 directors", [
    {"$match": {"director": {"$ne": None}}},
    {"$group": {"_id": "$director", "count": {"$sum": 1}}},
    {"$sort": {"count": -1}}, {"$limit": 10}])

run("Average movie duration (minutes)", [
    {"$match": {"type": "Movie", "duration": {"$ne": None}}},
    {"$addFields": {"mins": {"$toInt": {"$arrayElemAt": [{"$split": ["$duration", " "]}, 0]}}}},
    {"$group": {"_id": None, "avg_minutes": {"$avg": "$mins"}}}])
