class Student:
    def __init__(self, name, marks):
        if not 0 <= marks <= 100:
            raise ValueError(f"Invalid marks for {name}: {marks}")
        self.name = name
        self.marks = marks

    def calculate_grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 50:
            return "C"
        else:
            return "Needs improvement"

    def display_result(self):
        print(f"Name: {self.name} | Marks: {self.marks} | Grade: {self.calculate_grade()}")


students = []

data = [("Arun", 92), ("Priya", 78), ("Karthik", 55), ("Divya", 40), ("Ravi", 150)]

for name, marks in data:
    try:
        students.append(Student(name, marks))
    except ValueError as e:
        print("Error:", e)

print("\n--- Student Results ---")
for s in students:
    s.display_result()
