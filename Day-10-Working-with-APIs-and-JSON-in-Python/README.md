# Day 10 – Python APIs and JSON

## Overview
Today, I learned how APIs help different applications communicate and how JSON is used to exchange data between applications.

## Topics Covered

### 1. API Fundamentals
- Understanding APIs.
- How applications communicate using APIs.
- Introduction to GET requests.

### 2. JSON in Python
- Understanding JSON (JavaScript Object Notation).
- Converting Python dictionaries into JSON strings.
- Converting JSON strings into Python dictionaries.

### 3. Python JSON Module

Functions learned:

- `json.dumps()` – Converts Python data into a JSON string.
- `json.loads()` – Converts a JSON string into Python data.
- `json.dump()` – Writes JSON data into a file.
- `json.load()` – Reads JSON data from a file.

### 4. API Requests Using Python

Learned how to use the `requests` library.

- `requests.get()` – Sends a GET request.
- `response.status_code` – Checks the HTTP response status.
- `response.json()` – Converts the API response into Python data.

## Practical Exercises

1. Created a student dictionary containing name, age, qualification and skills.
2. Converted the dictionary into a JSON string using `json.dumps()`.
3. Converted JSON data back into a Python dictionary using `json.loads()`.
4. Retrieved user information using an API.
5. Displayed name, email and city from the API response.

## Mini Project – Student Information API Reader

Used the JSONPlaceholder API to retrieve user information.

API endpoint:
`https://jsonplaceholder.typicode.com/users/1`

Displayed:
- Name
- Email
- City

## Key Learnings

- Understanding API communication.
- Working with JSON data.
- Using Python's built-in JSON module.
- Sending API requests using the Requests library.
- Extracting information from API responses.

## Technologies Used

- Python
- JSON
- Requests Library
- REST API

## Learning Outcome

Successfully learned how to convert Python data into JSON, read JSON responses and retrieve information from an external API using Python.

**Status: Day 10 Completed!**
