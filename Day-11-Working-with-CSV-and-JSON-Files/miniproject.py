import csv

filename = "student_records.csv"

# Adding student details
name = input("Enter student name: ")
age = input("Enter student age: ")
course = input("Enter student course: ")

with open(filename, "a", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([name, age, course])

print("\nStudent record saved successfully!")

# Displaying all student records
with open(filename, "r") as file:
    reader = csv.reader(file)

    print("\nStudent Records:")

    for row in reader:
        print(row)