import json
import os
from datetime import datetime


# Student class (just holds the info for one student)
class Student:
    def __init__(self, student_id, name, age, course):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course

    # need this to save the student as json (dict)
    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "course": self.course
        }


# StudentManager handles adding, viewing, updating etc
class StudentManager:
    def __init__(self, filename="students.json"):
        self.filename = filename
        self.students = []

        # keeping count of what happens in this run, need it for the report later
        self.records_added = 0
        self.records_updated = 0
        self.records_deleted = 0

        self.load_students()

    def load_students(self):
        # if file doesn't exist yet, make one with empty list
        if not os.path.exists(self.filename):
            try:
                f = open(self.filename, "w")
                json.dump([], f)
                f.close()
            except:
                print("could not create the data file")
                return

        # now try to read whatever is in the file
        try:
            f = open(self.filename, "r")
            self.students = json.load(f)
            f.close()
        except json.JSONDecodeError:
            print("data file looks empty or broken, starting with no records")
            self.students = []
        except:
            print("something went wrong while reading the file")
            self.students = []

    def save_students(self):
        try:
            f = open(self.filename, "w")
            json.dump(self.students, f, indent=4)
            f.close()
        except:
            print("could not save the data")

    def add_student(self):
        student_id = input("Enter Student ID: ")
        student_id = student_id.strip()

        if student_id == "":
            print("Student ID can't be empty")
            return

        # check if this id is already taken
        for s in self.students:
            if s["student_id"] == student_id:
                print("Student ID already exists.")
                return

        name = input("Enter Name: ").strip()
        if name == "":
            print("Name can't be empty")
            return

        age_input = input("Enter Age: ")
        try:
            age = int(age_input)
        except ValueError:
            print("Invalid age, please enter a number")
            return

        if age <= 0:
            print("Age should be more than 0")
            return

        course = input("Enter Course: ").strip()
        if course == "":
            print("Course can't be empty")
            return

        new_student = Student(student_id, name, age, course)
        self.students.append(new_student.to_dict())
        self.save_students()

        self.records_added += 1
        print("Student added successfully.")

    def view_students(self):
        if len(self.students) == 0:
            print("No student records found.")
            return

        print("\nStudent Records\n")
        for s in self.students:
            print("ID : " + s["student_id"])
            print("Name : " + s["name"])
            print("Age : " + str(s["age"]))
            print("Course : " + s["course"])
            print("-" * 30)

    def search_student(self):
        student_id = input("Enter Student ID: ").strip()

        for s in self.students:
            if s["student_id"] == student_id:
                print("\nStudent Found")
                print("ID : " + s["student_id"])
                print("Name : " + s["name"])
                print("Age : " + str(s["age"]))
                print("Course : " + s["course"])
                return

        print("Student not found.")

    def update_student(self):
        student_id = input("Enter Student ID: ").strip()

        for s in self.students:
            if s["student_id"] == student_id:

                name = input("Enter New Name: ").strip()
                if name == "":
                    print("Name can't be empty")
                    return

                age_input = input("Enter New Age: ")
                try:
                    age = int(age_input)
                except ValueError:
                    print("Invalid age, please enter a number")
                    return

                if age <= 0:
                    print("Age should be more than 0")
                    return

                course = input("Enter New Course: ").strip()
                if course == "":
                    print("Course can't be empty")
                    return

                s["name"] = name
                s["age"] = age
                s["course"] = course

                self.save_students()
                self.records_updated += 1

                print("Student updated successfully.")
                return

        print("Student not found.")

    def delete_student(self):
        student_id = input("Enter Student ID: ").strip()

        for s in self.students:
            if s["student_id"] == student_id:
                self.students.remove(s)
                self.save_students()

                self.records_deleted += 1
                print("Student deleted successfully.")
                return

        print("Student not found.")

    def generate_report(self, report_file="report.txt"):
        try:
            f = open(report_file, "w")

            f.write("STUDENT RECORD MANAGER REPORT:\n")
            f.write("Total Student Records : " + str(len(self.students)) + "\n")
            f.write("Records Added : " + str(self.records_added) + "\n")
            f.write("Records Updated : " + str(self.records_updated) + "\n")
            f.write("Records Deleted : " + str(self.records_deleted) + "\n")
            f.write("Execution Time : " + str(datetime.now()) + "\n")

            f.close()
            print("Report saved as " + report_file)
        except:
            print("something went wrong while saving the report")