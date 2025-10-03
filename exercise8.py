class Student:
    def __init__(self, name: str):
        self.name = name
        self.grades = []

    def add_grade(self, score: float):
        self.grades.append(float(score))

    def average(self):
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        return f"{self.name} average: {self.average():.2f}"

class Classroom:
    def __init__(self):
        self.students = []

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

a = Student("Alice"); a.add_grade(95); a.add_grade(89)
b = Student("Bob"); b.add_grade(80); b.add_grade(76)
c = Student("Charlie"); c.add_grade(88); c.add_grade(82)
room = Classroom()
room.add_student(a); room.add_student(b); room.add_student(c)
print(a)
print(b)
print(c)
print("Classroom average:", room.class_average())
