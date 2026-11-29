#tuples in Python
student = ("Keerti", 85, "Python")

print(student)
print(student[0])
print(student[1])

#This produces an error because tuples cannot be modified.
skills = ("Python", "Java")
#skills.append("SQL")

#sets in python
numbers = {10, 20, 30, 10, 20}
print(numbers)

#adding element
skills = {"Python", "Java"}
skills.add("SQL")
print(skills)

#removing element
skills.remove("Java")
print(skills)

#List Comprehension
#Normal menthod
numbers = [1, 2, 3, 4, 5]
squares = []
for num in numbers:
    squares.append(num*num)
print(squares)

#using List Comprehensions
numbers = [1, 2, 3, 4, 5]
squares = [num * num for num in numbers]
print(squares)


#Dictionary comprehension
numbers = [1, 2, 3, 4, 5]
squares = {num:num*num for num in numbers}
print(squares)

