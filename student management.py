import tkinter as tk
from tkinter import messagebox
import os

class Student:
    def __init__(self, roll, name, course):
        self.roll = roll
        self.name = name
        self.course = course

    def __str__(self):
        return f"{self.roll},{self.name},{self.course}"


class StudentManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("🎓 Student Management System")
        self.root.geometry("500x500")
        self.filename = "students.txt"

        if not os.path.exists(self.filename):
            open(self.filename, "w").close()

        # GUI Components
        tk.Label(root, text="Student Management System", font=("Arial", 18, "bold"), fg="blue").pack(pady=10)

        frame = tk.Frame(root)
        frame.pack(pady=10)

        tk.Label(frame, text="Roll No:").grid(row=0, column=0, padx=5, pady=5)
        tk.Label(frame, text="Name:").grid(row=1, column=0, padx=5, pady=5)
        tk.Label(frame, text="Course:").grid(row=2, column=0, padx=5, pady=5)

        self.roll_entry = tk.Entry(frame)
        self.name_entry = tk.Entry(frame)
        self.course_entry = tk.Entry(frame)

        self.roll_entry.grid(row=0, column=1, padx=5, pady=5)
        self.name_entry.grid(row=1, column=1, padx=5, pady=5)
        self.course_entry.grid(row=2, column=1, padx=5, pady=5)

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Add", width=10, command=self.add_student).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="View", width=10, command=self.view_students).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Search", width=10, command=self.search_student).grid(row=0, column=2, padx=5)
        tk.Button(btn_frame, text="Delete", width=10, command=self.delete_student).grid(row=0, column=3, padx=5)

        self.output_box = tk.Text(root, height=12, width=55)
        self.output_box.pack(pady=10)

    # Function to add student
    def add_student(self):
        roll = self.roll_entry.get()
        name = self.name_entry.get()
        course = self.course_entry.get()

        if not roll or not name or not course:
            messagebox.showwarning("Input Error", "All fields are required!")
            return

        with open(self.filename, "a") as file:
            file.write(f"{roll},{name},{course}\n")

        messagebox.showinfo("Success", "Student added successfully!")
        self.clear_entries()

    # Function to view all students
    def view_students(self):
        self.output_box.delete(1.0, tk.END)
        with open(self.filename, "r") as file:
            students = file.readlines()

        if not students:
            self.output_box.insert(tk.END, "⚠️ No student records found.\n")
            return

        self.output_box.insert(tk.END, "📋 Student Records:\n")
        self.output_box.insert(tk.END, "-" * 50 + "\n")
        for s in students:
            roll, name, course = s.strip().split(",")
            self.output_box.insert(tk.END, f"Roll: {roll}\tName: {name}\tCourse: {course}\n")

    # Function to search student by roll
    def search_student(self):
        roll_to_find = self.roll_entry.get()
        self.output_box.delete(1.0, tk.END)

        with open(self.filename, "r") as file:
            students = file.readlines()

        for s in students:
            roll, name, course = s.strip().split(",")
            if roll == roll_to_find:
                self.output_box.insert(tk.END, f"🔍 Found: Roll: {roll}, Name: {name}, Course: {course}\n")
                return
        self.output_box.insert(tk.END, "❌ Student not found.\n")

    # Function to delete a student by roll
    def delete_student(self):
        roll_to_delete = self.roll_entry.get()
        with open(self.filename, "r") as file:
            students = file.readlines()

        updated = [s for s in students if not s.startswith(roll_to_delete + ",")]

        with open(self.filename, "w") as file:
            file.writelines(updated)

        messagebox.showinfo("Deleted", "Student deleted successfully!")
        self.clear_entries()

    def clear_entries(self):
        self.roll_entry.delete(0, tk.END)
        self.name_entry.delete(0, tk.END)
        self.course_entry.delete(0, tk.END)


# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = StudentManagementSystem(root)
    root.mainloop()

