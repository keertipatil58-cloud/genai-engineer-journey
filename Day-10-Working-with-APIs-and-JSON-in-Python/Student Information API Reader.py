import requests

url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url)

if response.status_code == 200:
    student = response.json()

    print("Student Information")
    print("Name:", student["name"])
    print("Email:", student["email"])
    print("City:", student["address"]["city"])
else:
    print("Unable to fetch information")


#another example
import json
student = {
    "name":"Keerti",
    "age":21,
    "qualification":"BE",
    "skills":["Python", "SQL", "Java"]
}
json_data = json.dumps(student)
print(json_data)

student = json.loads(json_data)
print(student)

import requests
url="https://jsonplaceholder.typicode.com/users/1"
response = requests.get(url)
if response.status_code == 200:
    student = response.json()
    print("Student Information")
    print("Name:", student["name"])
    print("Email:", student["email"])
    print("City:", student["address"]["city"])
else:
    print("Unable to fetch information")
    