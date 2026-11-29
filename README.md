# Netflix Titles Analysis with MongoDB

Big Data Analytics (BCS714D) project. It stores about 8,800 Netflix titles in MongoDB, analyzes them with aggregation pipelines, and shows the results as charts and a small dashboard.

## What it does
- Loads the dataset into MongoDB (`load_data.py`)
- Runs aggregation queries: movies vs TV shows, top countries, top genres, top directors, average movie duration (`queries.py`)
- Shows CRUD operations (`crud_demo.py`)
- Shows how an index cuts the documents scanned from 8,807 to 1,147 (`index_demo.py`)
- Saves charts as PNGs (`charts.py`)
- Runs an interactive Streamlit dashboard (`app.py`)

## Tech stack
MongoDB, Python, PyMongo, Pandas, Matplotlib, Streamlit

## How to run (macOS)
1. Install MongoDB: `brew tap mongodb/brew && brew install mongodb-community`, then `brew services start mongodb-community`
2. Create a virtual environment: `python3 -m venv venv && source venv/bin/activate`
3. Install packages: `pip install pymongo pandas matplotlib streamlit`
4. Download `netflix_titles.csv` from Kaggle ("Netflix Movies and TV Shows") into this folder
5. Run these in order:

        python load_data.py
        python queries.py
        python crud_demo.py
        python index_demo.py
        python charts.py
        python -m streamlit run app.py

## Team
- S Anushka, 1DB23CI085
- Shruthi M G, 1DB23CI101

Guide: Ravi Sir
