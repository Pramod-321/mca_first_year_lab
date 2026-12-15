import pymongo
con=pymongo.MongoClient("mongodb://localhost:27017/")

db=con["college"]
col=db["Student"]

# # 1. InsertOne
# col.insert_one({"name": "Rahul", "age": 20})
# print("One record inserted")

# # 2. InsertMany
# col.insert_many([
#     # {"name": "Amit", "age": 21},
#     # {"name": "Priya", "age": 22}
#     {"name": "supriya", "age": 22},
#     {"name": "riya", "age": 22},
#     {"name": "Piya", "age": 22},
# ])
# print("Multiple records inserted")

# print("All Records:")
# for x in col.find():
#     print(x)

# 4. FindOne
print("Single Record:")
print(col.find_one({"name": "Rahul"}))

