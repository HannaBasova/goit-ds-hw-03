from pymongo import MongoClient
from pymongo.server_api import ServerApi
import os
from dotenv import load_dotenv

load_dotenv()

client = MongoClient(os.getenv('MONGO_URI'),server_api = ServerApi('1') )

db = client.pets_db

if __name__ == "__main__":
    try:
        client.admin.command('ping')
        print("Pinged your deployment. You successfully connected to MongoDB!")
    except Exception as e:
        print(e)
    db.cats.delete_many({})

    db.cats.insert_many([
        {'name':'barsik',
         'age': 3,
         'features': ["ходить в капці", "дає себе гладити", "рудий"],

        },
    {'name':'Lara',
         'age': 12,
         'features': ["ходить в лоток", "не дає себе гладити", "сивий"],

        },
    {'name':'boris',
         'age': 5,
         'features': ["ходить", "дає себе гладити", "білий"],

        },


])

    print("Базу створено та дані додано!")