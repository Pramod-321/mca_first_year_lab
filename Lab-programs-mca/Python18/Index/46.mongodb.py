#Demonstrate crud operation using python mongodb. 

from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["mydatabase"]

col = db["students"]

col.insert_one({
    "name": "Rahul",
    "age": 20
})

print("Data inserted successfully!")