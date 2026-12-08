#Write a python program to create “employee” collection with 
# fields” (ID, name, address, phone, email and dept) in mongoDB. Perform the following operations. 
# ● Display all employees in “Accounts” department 
# ● Delete employee with ID – 210345 
# ● Update phone with new phone for employee ID- 123 


import pymongo

client = pymongo.MongoClient("mongodb://localhost:27017/")
db = client["Company"]
col = db["employee"]

# Insert employees
col.insert_many([
    {"ID": 210345, "name": "Rahul", "address": "Pune",
     "phone": "9876543210", "email": "rahul@gmail.com",
     "dept": "Accounts"},

    {"ID": 123, "name": "Riddhi", "address": "Mumbai",
     "phone": "9876543211", "email": "riddhi@gmail.com",
     "dept": "HR"},

    {"ID": 124, "name": "Amit", "address": "Nashik",
     "phone": "9876543212", "email": "amit@gmail.com",
     "dept": "Accounts"}
])

# Display Accounts department
print("Accounts Department Employees:")
for x in col.find({"dept": "Accounts"}):
    print(x)

# Delete employee ID 210345
col.delete_one({"ID": 210345})
print("Employee Deleted")

# Update phone number of employee ID 123
col.update_one(
    {"ID": 123},
    {"$set": {"phone": "9999999999"}}
)
print("Phone Number Updated")