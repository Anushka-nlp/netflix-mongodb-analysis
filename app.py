import streamlit as st
import pandas as pd
from pymongo import MongoClient

col = MongoClient()["netflix_db"]["titles"]
st.title("Netflix Titles Analysis (MongoDB)")

kind = st.selectbox("Type", ["All", "Movie", "TV Show"])
match = {} if kind == "All" else {"type": kind}

data = list(col.aggregate([
    {"$match": match},
    {"$project": {"g": {"$split": ["$listed_in", ", "]}}},
    {"$unwind": "$g"},
    {"$group": {"_id": "$g", "count": {"$sum": 1}}},
    {"$sort": {"count": -1}}, {"$limit": 10}]))
st.subheader("Top genres")
st.bar_chart(pd.DataFrame(data).set_index("_id"))
st.metric("Total titles", col.count_documents(match))
