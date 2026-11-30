# Q2. JSON

# Ek employee dictionary banao:
# employee = {    "id": 101,    "name": "Abhinav",    "age": 29,    "department": "IT",    "salary": 55000}

# Tasks:
# 1. Is dictionary ko employee.json mein save karo.
# 2. JSON file read karo.
# 3. Employee ka name aur salary print karo.


import json

employee = {    
    "id": 101,    "name": "Abhinav",    "age": 29,    "department": "IT",    "salary": 55000}

with open("employee.json", "w") as file:
    json.dump(employee, file, indent=4)

print("Data save successfully !!")
print("-----------------------------------------")

with open("employee.json", "r") as file:
    data = json.load(file)

print(data["name"])
print(data["salary"])