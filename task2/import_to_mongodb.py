import json
from pymongo import MongoClient
from pymongo.server_api import ServerApi
import os
from dotenv import load_dotenv

load_dotenv()


client = MongoClient(os.getenv("MONGO_URI"),server_api = ServerApi('1'))
db = client.parsing_db

with open ("authors.json", 'r', encoding='utf-8') as f:
    authors = json.load(f)
    if authors:
        db.authors.delete_many({})  # очистим коллекцию, если нужно
        db.authors.insert_many(authors)
    print(f"Loaded {len(authors)} authors")

with open ('quotes.json', 'r', encoding='utf-8') as f:
    quotes = json.load(f)
    if quotes:
        db.quotes.delete_many({})
        db.quotes.insert_many(quotes)
    print((f"Loaded {len(quotes)} quotes"))