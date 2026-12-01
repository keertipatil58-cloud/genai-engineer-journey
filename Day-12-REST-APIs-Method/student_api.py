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
    print("Unable to retrieve Student Information")

import requests

url = "https://jsonplaceholder.typicode.com/users"

student = {
    "name": "Keerti",
    "email": "keerti@gmail.com",
    "course": "GenAI",
    "age": 21
}

response = requests.post(url, json=student)
if response.status_code == 201:
    print("Student created Successfully!")
    print("Student Details:")
    print(response.json())
else:
    print("Unable to create Student!")


import requests

url = "https://jsonplaceholder.typicode.com/users/1"

updated_student = {
    "id": 1,
    "name": "Keerti Patil",
    "email": "keertipatil@gmail.com",
    "course": "GenAI"
}

response = requests.put(url, json=updated_student)

if response.status_code == 200:
    print("Student updated successfully!")
    print("Updated Student Details:")
    print(response.json())

else:
    print("Unable to update student!")


import requests

url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.delete(url)

if response.status_code == 200:
    print("Student record deleted successfully!")

else:
    print("Unable to delete student record!")