from pymongo import MongoClient
from pymongo.server_api import ServerApi
import os
from dotenv import load_dotenv

load_dotenv()
client = MongoClient(os.getenv('MONGO_URI'),server_api = ServerApi('1') )

db = client.pets_db
#Реалізуйте функцію для виведення всіх записів із колекції.

def show_all()->list[dict]:
    return list(db.cats.find())



#Реалізуйте функцію, яка дозволяє користувачеві ввести ім'я кота
#та виводить інформацію про цього кота.

def find_by_name(name:str)-> dict | str:
    cat = db.cats.find_one({'name':name})
    if cat:
        return cat
    else:
        return f"Кота з ім'ям {name} не знайдено"



#Створіть функцію, яка дозволяє користувачеві оновити вік кота за ім'ям.

def update_age_by_name(name:str,age:int)->str:
    res =  db.cats.update_one({'name':name}, {'$set':{'age':age}},upsert=False)
    if res.matched_count == 0:
        return f"Кота з ім'ям {name} не знайдено"
    elif res.modified_count == 0:
        return f'Кіт {name} вже має встановлений вік {age}'
    else:
        return f'Вік кота  {name} оновлено до {age} '




#Створіть функцію, яка дозволяє додати нову характеристику до списку features кота за ім'ям

def add_features(name:str,feature:str)->str:
    res = db.cats.update_one({'name':name},{'$addToSet':{"features":feature}})
    if res.matched_count == 0:
        return f"Кота з ім'ям {name} не знайдено"
    if res.modified_count == 0:
        return f"Кіт {name} вже має характеристику {feature}"
    else:
        return f'Коту {name} додано feature {feature} '



# Реалізуйте функцію для видалення запису з колекції за ім'ям тварини.


def delete_record(name:str)->str:
    res = db.cats.delete_one({'name':name})
    if res.deleted_count == 0:
        return f"Кота з ім'ям {name} не знайдено"
    else:
        return f"Кота {name} видалено"



#Реалізуйте функцію для видалення всіх записів із колекції.

def delete_all_records()->str:
    res = db.cats.delete_many({})
    if res.deleted_count == 0:
        return "Колекція вже порожня"
    else:
        return f'всі записи видалено ({res.deleted_count} документів)'




