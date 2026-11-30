import csv

students = [
    ["Name", "Age", "Course"],
    ["Keerti", 21, "GenAI"],
    ["Rahul", 22, "Python"],
    ["Priya", 21, "Data Science"]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(students)

print("Student data saved successfully!")


import csv

with open("students.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)