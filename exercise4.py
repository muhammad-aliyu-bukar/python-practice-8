from typing import List

class Student:
    def __init__(self, name: str):
        self.name = name
        self.grades: List[float] = []

    def add_grade(self, grade: float):
        self.grades.append(float(grade))

    def average(self):
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        return f"{self.name} grades: {self.grades}, average = {self.average():.2f}"

class School:
    def __init__(self):
        self.students: List[Student] = []

    def add_student(self, student: Student):
        self.students.append(student)

    def class_average(self):
        if not self.students:
            return 0.0
        total = 0.0
        count = 0
        for s in self.students:
            total += sum(s.grades)
            count += len(s.grades)
        return (total / count) if count else 0.0

alice = Student("Alice")
alice.add_grade(90); alice.add_grade(85); alice.add_grade(80)
bob = Student("Bob")
bob.add_grade(70); bob.add_grade(75); bob.add_grade(65)
school = School()
school.add_student(alice); school.add_student(bob)
print(alice)
print(bob)
print("Class average:", school.class_average())
