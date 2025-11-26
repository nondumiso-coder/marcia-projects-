# student_grade_tracker.py

class Student:
    def _init_(self, name, grade, year):
        self.name = name
        self.grade = grade
        self.year = year
        self.check_in_time = None
        self.check_out_time = None

class GradeTracker:
    def _init_(self):
        self.students = {}

    def add_student(self, name, grade, year):
        if name not in self.students:
            self.students[name] = Student(name, grade, year)
            print(f"Student '{name}' added successfully.")
        else:
            print(f"Student '{name}' already exists.")

    def check_in(self, name):
        if name in self.students:
            student = self.students[name]
            if student.check_in_time is None:
                student.check_in_time = datetime.datetime.now().strftime("%H:%M:%S")
                print(f"Student '{name}' checked in at {student.check_in_time}.")
            else:
                print(f"Student '{name}' is already checked in.")
        else:
            print(f"Student '{name}' not found.")

    def check_out(self, name):
        if name in self.students:
            student = self.students[name]
            if student.check_in_time is not None and student.check_out_time is None:
                student.check_out_time = datetime.datetime.now().strftime("%H:%M:%S")
                print(f"Student '{name}' checked out at {student.check_out_time}.")
            elif student.check_out_time is not None:
                print(f"Student '{name}' is already checked out.")
            else:
                print(f"Student '{name}' is not checked in.")
        else:
            print(f"Student '{name}' not found.")

    def view_student(self, name):
        if name in self.students:
            student = self.students[name]
            print(f"Name: {student.name}")
            print(f"Grade: {student.grade}")
            print(f"Year: {student.year}")
            print(f"Check-in Time: {student.check_in_time}")
            print(f"Check-out Time: {student.check_out_time}")
        else:
            print(f"Student '{name}' not found.")

    def view_all_students(self):
        if self.students:
            for student in self.students.values():
                print(f"Name: {student.name}")
                print(f"Grade: {student.grade}")
                print(f"Year: {student.year}")
                print(f"Check-in Time: {student.check_in_time}")
                print(f"Check-out Time: {student.check_out_time}")
                print("------------------------")
        else:
            print("No students available.")

def main():
    grade_tracker = GradeTracker()

    while True:
        print("\nStudent Grade Tracker")
        print("1. Add Student")
        print("2. Check-in Student")
        print("3. Check-out Student")
        print("4. View Student")
        print("5. View All Students")
        print("6. Quit")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            name = input("Enter student name: ")
            grade = input("Enter student grade: ")
            year = input("Enter student year: ")
            grade_tracker.add_student(name, grade, year)
        elif choice == '2':
            name = input("Enter student name: ")
            grade_tracker.check_in(name)
        elif choice == '3':
            name = input("Enter student name: ")
            grade_tracker.check_out(name)
        elif choice == '4':
            name = input("Enter student name: ")
            grade_tracker.view_student(name)
        elif choice == '5':
            grade_tracker.view_all_students()
        elif choice == '6':
            print("Goodbye!")
            break
 

