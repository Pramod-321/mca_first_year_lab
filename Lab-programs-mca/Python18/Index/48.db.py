#Write a python program to perform following operations. on MongoDB Database.

import pymongo

client = pymongo.MongoClient("mongodb://localhost:27017/")
db = client["Company"]
col = db["EMP"]

# Insert 5 documents
col.insert_many([
    {"Emp-name": "Rahul", "Emp-mobile": "11111", "Emp": 101, "sal": 7000, "Age": 22},
    {"Emp-name": "Riddhi", "Emp-mobile": "22222", "Emp": 102, "sal": 9000, "Age": 23},
    {"Emp-name": "Amit", "Emp-mobile": "33333", "Emp": 103, "sal": 12000, "Age": 25},
    {"Emp-name": "Priya", "Emp-mobile": "44444", "Emp": 104, "sal": 5000, "Age": 21},
    {"Emp-name": "Sneha", "Emp-mobile": "55555", "Emp": 105, "sal": 8000, "Age": 24}
])

# Find salary between 5000 and 10000
print("Employees with salary between 5000 and 10000:")
for x in col.find({"sal": {"$gte": 5000, "$lte": 10000}}):
    print(x)

# Update Riddhi's mobile number
col.update_one(
    {"Emp-name": "Riddhi"},
    {"$set": {"Emp-mobile": "99999"}}
)
print("Mobile Number Updated")

# Display employees in Age order
print("Employees in Age Order:")
for x in col.find().sort("Age", 1):
    print(x)