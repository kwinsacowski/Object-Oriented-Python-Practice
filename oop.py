class Student:
    def __init__(self, name, email, grades):
        self.name = name
        self.email = email
        self.grades = grades

    def add_grade(self, grade):
        if isinstance(grade, list):
            self.grades.extend(grade)
        else:
            self.grades.append(grade)

    def average_grade(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def display_info(self):
        info = f"Name: {self.name}\nEmail: {self.email}\nGrades: {self.grades}\n Average Grade: {self.average_grade():.2f}"
        print(f"Student Information:\n{info}")

student1 = Student('Austin', 'austin@example.com', [95, 90, 88])
student2 = Student('Michael', 'michael.colt@example.com', [92, 88, 95])
student3 = Student('Mark', 'mma-mark@example.com', [76, 82, 89])

student1.add_grade([100, 98])
student2.add_grade([85, 87])
student3.add_grade([91, 93])

student1.display_info()
student2.display_info()
student3.display_info()
