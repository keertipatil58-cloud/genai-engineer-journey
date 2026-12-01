#HTTP Methods
#1. GET Method
import requests

url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url)

print(response.status_code)
print(response.json())

#2. POST Method
import requests

url = "https://jsonplaceholder.typicode.com/posts"

student = {
    "name": "Keerti",
    "course": "GenAI",
    "age": 21
}

response = requests.post(url, json=student)

print(response.status_code)
print(response.json())

#3.PUT Method
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

updated_data = {
    "id": 1,
    "title": "Learning GenAI",
    "body": "Learning REST APIs using Python",
    "userId": 1
}

response = requests.put(url, json=updated_data)

print(response.status_code)
print(response.json())

#4. PATCH Method
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

updated_data = {
    "title": "My GenAI Journey"
}

response = requests.patch(url, json=updated_data)

print(response.status_code)
print(response.json())

#5. DELETE Request
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.delete(url)

print(response.status_code)
print("Record deleted successfully!")