from pymongo import MongoClient
col = MongoClient()["netflix_db"]["titles"]

print("CREATE")
col.insert_one({"show_id": "s9999", "type": "Movie", "title": "My Demo Movie",
                "release_year": 2026, "country": "India"})
print(col.find_one({"show_id": "s9999"}))

print("\nREAD")
print(col.find_one({"title": "My Demo Movie"}))

print("\nUPDATE")
col.update_one({"show_id": "s9999"}, {"$set": {"rating": "PG"}})
print(col.find_one({"show_id": "s9999"}))

print("\nDELETE")
col.delete_one({"show_id": "s9999"})
print("Deleted:", col.find_one({"show_id": "s9999"}) is None)
