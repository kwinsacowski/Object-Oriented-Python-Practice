# 📘  Object-Oriented Python Practice

## 📌 Project Overview

This project demonstrates fundamental **Object-Oriented Programming (OOP)** concepts in Python while practicing common data structures such as **lists, tuples, sets, and dictionaries**. The program models students, manages their grades, and performs various operations such as calculating averages, ensuring data immutability, and aggregating grade data.

This assignment was completed as part of an Advanced Python learning exercise and follows all provided requirements.

---

## 🎯 Objectives

* Practice creating and using Python classes
* Apply object-oriented programming principles
* Work with Python data types:

  * Lists
  * Tuples
  * Sets
  * Dictionaries
* Demonstrate understanding of mutability vs immutability
* Use safe dictionary access methods

---

## 🧱 Project Structure

```
student-management-system/
│
├── student.py        # Main Python script
└── README.md         # Project documentation
```

---

## 🧑‍🎓 Features

 ✅ Student Class
Each student has:

* **Name**
* **Email**
* **Grades (list of integers)**

Available methods:
* `add_grade(grade)` – Adds a single grade or a list of grades
* `average_grade()` – Calculates and returns the average grade
* `display_info()` – Prints student details and average
* `grades_tuple()` – Returns grades as an immutable tuple

---

### ✅ Object Creation

* Three student objects are created with unique names, emails, and grades
* Additional grades are added using class methods
* Student information and averages are displayed

---

### ✅ Dictionary & Set Integration

* A dictionary maps **student email → Student object**
* A helper function safely retrieves students using `.get()`
* A set collects and prints **all unique grades across students**

---

### ✅ Tuple Immutability Demonstration

* Student grades are converted to a tuple
* An attempt to modify the tuple raises a `TypeError`
* The exception is handled using `try/except` to demonstrate immutability

---

### ✅ List Operations

* The last grade is removed from each student using `.pop()`
* The first and last grades are accessed and printed
* The total number of grades per student is displayed using `len()`

---

### ⭐ Bonus Feature

* Counts how many grades across all students are **above 90**

---

## ▶️ How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/kwinsacowski/Object-Oriented-Python-Practice
   ```

2. Navigate to the project folder:

   ```bash
   cd Object-Oriented-Python-Practice
   ```

3. Run the script:

   ```bash
   oop.py
   ```

---

## 🧠 Concepts Demonstrated

* Object-Oriented Programming (OOP)
* Data encapsulation
* Mutability vs immutability
* Iteration and conditional logic
* Safe dictionary access
* Error handling with `try/except`

---

## 🛠 Technologies Used

* **Python 3**

---

## 📎 Notes

* Bonus email validation using regular expressions was optional and not required for core functionality
* Code is written using beginner-friendly syntax without advanced shortcuts

---

## ✨ Author

**Kayla Salmon**

---

## 📄 License

This project is for educational purposes.
