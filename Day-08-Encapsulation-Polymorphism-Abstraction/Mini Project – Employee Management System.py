from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    def show_salary(self):
        print("Salary:", self.__salary)

    @abstractmethod
    def calculate_bonus(self):
        pass


class Developer(Employee):
    def calculate_bonus(self):
        print("Developer bonus:", 5000)


class Tester(Employee):
    def calculate_bonus(self):
        print("Tester bonus:", 3000)


developer = Developer("Keerti", 30000)
tester = Tester("Raj", 25000)

developer.show_salary()
developer.calculate_bonus()

tester.show_salary()
tester.calculate_bonus()