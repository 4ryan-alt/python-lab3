class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.__marks = marks

    def average(self):
        return sum(self.__marks) / len(self.__marks)

    def result(self):
        for mark in self.__marks:
            if mark < 40:
                return "Fail"
        return "Pass"


def display_student(name, roll, marks):
    student = Student(name, roll, marks)
    print(f"Name: {student.name}")
    print(f"Roll: {student.roll}")
    print(f"Average: {student.average():.2f}")
    print(f"Result: {student.result()}")
