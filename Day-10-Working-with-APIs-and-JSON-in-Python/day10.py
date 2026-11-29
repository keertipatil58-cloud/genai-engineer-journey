#JSON
{
    "name":"Keerti",
    "age":21,
    "qualification":"BE",
    "skills":["Python", "SQL", "Java"]
}

#Python Dictionary to JSON
import json

student = {
    "name":"Keerti",
    "age":21,
    "course":"GenAI"
}

json_data = json.dumps(student)

print(json_data)
print(type(json_data))

#JSON to Python Dictionary
import json

json_data = '{"name":"Keerti", "age":21}'

student = json.loads(json_data)

print(student)
print(student["name"])

#josn.dump() - write JSON into a file

import json
student = {
    "name":"Keerti",
    "age":21,
    "qualification":"BE",
    "skills":["Python", "SQL", "Java"]
}

with open("student.json","w") as file:
    json.dump(student, file, indent=4)

print("Student Details Saved Successfully!")


#json.load() - Read JSON from a file
import json

with open("student.json", "r") as file:
    student = json.load(file)

print(student)
print("Name:", student["name"])
print("Age:", student["age"])
print("Skills:", student["skills"])

#introduction to API Requests
import requests

response = requests.get("http://jsonplaceholder.typicode.com/users/1")

print(response.status_code)
data = response.json()
print(data)