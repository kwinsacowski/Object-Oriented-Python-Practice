#part 1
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
    #part 4.1
    def grades_tuple(self):
        return tuple(self.grades)

#part 2
student1 = Student('Austin', 'austin@example.com', [95, 90, 88])
student2 = Student('Michael', 'michael.colt@example.com', [92, 88, 95])
student3 = Student('Mark', 'mma-mark@example.com', [76, 82, 89])

student1.add_grade([100, 98])
student2.add_grade([85, 87])
student3.add_grade([91, 93])

student1.display_info()
student2.display_info()
student3.display_info()

#part 3
student_dict = {
    student1.email: student1,
    student2.email: student2,
    student3.email: student3,
}

def get_student_by_email(email):
    student = student_dict.get(email)
    if student:
        return student
    else:
        return f"No student found with email: {email}"

unique_grades = set()
for student in student_dict.values():
    unique_grades.update(student.grades)
print(f"Unique grades across all students: {unique_grades}")
    
#part 4.2 
grades = student1.grades_tuple()
print(f"Grades for {student1.name}: {grades}")

try:
    grades[0] = 67
except TypeError:
    print("Cannot modify grades tuple. It is immutable.")

#part 5
for student in student_dict.values():
    student.grades.pop(-1)

for student in student_dict.values():
    print(f"First Grade: {student.grades[0]}, Last Grade: {student.grades[-1]}  ")

for student in student_dict.values():
    print(f"{student.name} : number of grades: {len(student.grades)}    ")

count_above_90 = 0

#part 6.2
for student in student_dict.values():
    for grade in student.grades:
        if grade > 90:
            count_above_90 += 1
print(f"Number of grades above 90: {count_above_90}")