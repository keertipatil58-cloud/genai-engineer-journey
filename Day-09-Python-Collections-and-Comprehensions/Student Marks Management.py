#This project uses dictionary comprehensions and conditions
students = {
    "Keerti" : 85,
    "Raj" : 75,
    "Karunya" : 90,
    "Alex" : 65
}
passed_students = {
    name : marks
    for name,marks in students.items()
    if marks >= 70
} 

print("Passed Students:")
print(passed_students)