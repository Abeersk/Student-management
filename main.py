# import json
# import os
# from datetime import date

# # -----------------------------
# # Helper Functions
# # -----------------------------
# def load_data(filename):
#     if not os.path.exists(filename):
#         with open(filename, "w") as f:
#             json.dump([], f)
#     with open(filename, "r") as f:
#         return json.load(f)

# def save_data(filename, data):
#     with open(filename, "w") as f:
#         json.dump(data, f, indent=4)

# # -----------------------------
# # Student Management
# # -----------------------------
# def manage_students():
#     filename = "students.json"
#     students = load_data(filename)

#     while True:
#         print("\n--- Student Management ---")
#         print("1. Add Student")
#         print("2. View Students")
#         print("3. Edit Student")
#         print("4. Delete Student")
#         print("5. Search Student")
#         print("6. Back to Main Menu")

#         choice = input("Enter choice: ")

#         if choice == "1":
#             name = input("Name: ")
#             age = input("Age: ")
#             clas = input("Class: ")
#             roll = input("Roll No: ")
#             students.append({"name": name, "age": age, "class": clas, "roll": roll})
#             save_data(filename, students)
#             print("✅ Student added successfully!")

#         elif choice == "2":
#             print("\nAll Students:")
#             for s in students:
#                 print(s)

#         elif choice == "3":
#             roll = input("Enter Roll No to Edit: ")
#             for s in students:
#                 if s["roll"] == roll:
#                     s["name"] = input("New Name: ") or s["name"]
#                     s["age"] = input("New Age: ") or s["age"]
#                     s["class"] = input("New Class: ") or s["class"]
#                     save_data(filename, students)
#                     print("✅ Updated successfully!")
#                     break
#             else:
#                 print("❌ Student not found.")

#         elif choice == "4":
#             roll = input("Enter Roll No to Delete: ")
#             students = [s for s in students if s["roll"] != roll]
#             save_data(filename, students)
#             print("✅ Deleted successfully!")

#         elif choice == "5":
#             keyword = input("Enter name or roll: ").lower()
#             found = [s for s in students if keyword in s["name"].lower() or keyword in s["roll"].lower()]
#             for s in found:
#                 print(s)
#             if not found:
#                 print("❌ No student found.")

#         elif choice == "6":
#             break

#         else:
#             print("Invalid choice!")

# # -----------------------------
# # Teacher Management
# # -----------------------------
# def manage_teachers():
#     filename = "teachers.json"
#     teachers = load_data(filename)

#     while True:
#         print("\n--- Teacher Management ---")
#         print("1. Add Teacher")
#         print("2. View Teachers")
#         print("3. Edit Teacher")
#         print("4. Delete Teacher")
#         print("5. Back to Main Menu")

#         choice = input("Enter choice: ")

#         if choice == "1":
#             name = input("Name: ")
#             subject = input("Subject: ")
#             contact = input("Contact: ")
#             teachers.append({"name": name, "subject": subject, "contact": contact})
#             save_data(filename, teachers)
#             print("✅ Teacher added successfully!")

#         elif choice == "2":
#             for t in teachers:
#                 print(t)

#         elif choice == "3":
#             name = input("Enter Teacher Name to Edit: ")
#             for t in teachers:
#                 if t["name"].lower() == name.lower():
#                     t["subject"] = input("New Subject: ") or t["subject"]
#                     t["contact"] = input("New Contact: ") or t["contact"]
#                     save_data(filename, teachers)
#                     print("✅ Updated successfully!")
#                     break
#             else:
#                 print("❌ Teacher not found.")

#         elif choice == "4":
#             name = input("Enter Teacher Name to Delete: ")
#             teachers = [t for t in teachers if t["name"].lower() != name.lower()]
#             save_data(filename, teachers)
#             print("✅ Deleted successfully!")

#         elif choice == "5":
#             break

#         else:
#             print("Invalid choice!")

# # -----------------------------
# # Library Management
# # -----------------------------
# def manage_books():
#     filename = "books.json"
#     books = load_data(filename)

#     while True:
#         print("\n--- Library Management ---")
#         print("1. Add Book")
#         print("2. View Books")
#         print("3. Search Book")
#         print("4. Delete Book")
#         print("5. Back to Main Menu")

#         choice = input("Enter choice: ")

#         if choice == "1":
#             title = input("Title: ")
#             author = input("Author: ")
#             copies = input("Copies: ")
#             books.append({"title": title, "author": author, "copies": copies})
#             save_data(filename, books)
#             print("✅ Book added!")

#         elif choice == "2":
#             for b in books:
#                 print(b)

#         elif choice == "3":
#             keyword = input("Enter title/author: ").lower()
#             found = [b for b in books if keyword in b["title"].lower() or keyword in b["author"].lower()]
#             for b in found:
#                 print(b)
#             if not found:
#                 print("❌ No book found.")

#         elif choice == "4":
#             title = input("Enter Title to Delete: ")
#             books = [b for b in books if b["title"].lower() != title.lower()]
#             save_data(filename, books)
#             print("✅ Deleted successfully!")

#         elif choice == "5":
#             break

#         else:
#             print("Invalid choice!")

# # -----------------------------
# # Attendance Management
# # -----------------------------
# def manage_attendance():
#     filename = "attendance.json"
#     attendance = load_data(filename)
#     if not isinstance(attendance, dict):
#         attendance = {}

#     students = load_data("students.json")
#     today = str(date.today())
#     print(f"\n--- Mark Attendance ({today}) ---")

#     if today not in attendance:
#         attendance[today] = {}

#     for s in students:
#         roll = s["roll"]
#         name = s["name"]
#         status = input(f"{name} (Present/Absent): ").capitalize()
#         if status not in ["Present", "Absent"]:
#             status = "Absent"
#         attendance[today][roll] = {"name": name, "status": status}

#     save_data(filename, attendance)
#     print("✅ Attendance saved!")

# # -----------------------------
# # Main Menu
# # -----------------------------
# def main_menu():
#     while True:
#         print("\n=== School Management System ===")
#         print("1. Manage Students")
#         print("2. Manage Teachers")
#         print("3. Manage Library")
#         print("4. Manage Attendance")
#         print("5. Exit")

#         choice = input("Enter choice: ")

#         if choice == "1":
#             manage_students()
#         elif choice == "2":
#             manage_teachers()
#         elif choice == "3":
#             manage_books()
#         elif choice == "4":
#             manage_attendance()
#         elif choice == "5":
#             print("Goodbye! 👋")
#             break
#         else:
#             print("Invalid choice! Try again.")

# # -----------------------------
# # Run Program
# # -----------------------------
# if __name__ == "__main__":
#     main_menu()


"""
-----------------------------------------------
🎓 SCHOOL MANAGEMENT SYSTEM (CLI Version)
-----------------------------------------------
Description:
A simple, lightweight command-line school system
that manages Students, Teachers, Library, and
Attendance records — stored in JSON files.

Author: Muhammad Abeer
Language: Python 3
-----------------------------------------------
"""

import json
import os
from datetime import date

# ============================================================
# Helper Functions for JSON Data Handling
# ============================================================

def load_data(filename):
    """Load data from JSON file; create file if not exists."""
    if not os.path.exists(filename):
        with open(filename, "w") as f:
            json.dump([], f)
    with open(filename, "r") as f:
        return json.load(f)

def save_data(filename, data):
    """Save data to JSON file with proper formatting."""
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)


# ============================================================
#  STUDENT MANAGEMENT
# ============================================================

def manage_students():
    filename = "students.json"
    students = load_data(filename)

    while True:
        print("\n-------------------------------")
        print("📘 STUDENT MANAGEMENT MENU")
        print("-------------------------------")
        print("1️⃣  Add New Student")
        print("2️⃣  View All Students")
        print("3️⃣  Edit Student Record")
        print("4️⃣  Delete Student")
        print("5️⃣  Search Student")
        print("6️⃣  Back to Main Menu")
        choice = input("\n👉 Enter your choice: ")

        if choice == "1":
            print("\n🆕 Add New Student")
            name = input("Name: ").title()
            age = input("Age: ")
            clas = input("Class: ")
            roll = input("Roll No: ")

            students.append({
                "name": name,
                "age": age,
                "class": clas,
                "roll": roll
            })
            save_data(filename, students)
            print(f"✅ Student '{name}' added successfully!")

        elif choice == "2":
            print("\n📋 All Students:")
            if not students:
                print("⚠️ No records found.")
            for s in students:
                print(f"• {s['roll']} | {s['name']} | Class {s['class']} | Age {s['age']}")

        elif choice == "3":
            roll = input("\nEnter Roll No to edit: ")
            for s in students:
                if s["roll"] == roll:
                    print(f"Editing record for {s['name']}...")
                    s["name"] = input("New Name (leave blank to keep same): ") or s["name"]
                    s["age"] = input("New Age: ") or s["age"]
                    s["class"] = input("New Class: ") or s["class"]
                    save_data(filename, students)
                    print("✅ Student record updated!")
                    break
            else:
                print("❌ Student not found.")

        elif choice == "4":
            roll = input("\nEnter Roll No to delete: ")
            updated = [s for s in students if s["roll"] != roll]
            if len(updated) < len(students):
                save_data(filename, updated)
                students = updated
                print("🗑️ Student deleted successfully!")
            else:
                print("❌ No student found with that roll number.")

        elif choice == "5":
            keyword = input("\nSearch by name or roll: ").lower()
            found = [s for s in students if keyword in s["name"].lower() or keyword in s["roll"].lower()]
            if found:
                for s in found:
                    print(f"• {s['roll']} | {s['name']} | Class {s['class']} | Age {s['age']}")
            else:
                print("⚠️ No student matched your search.")

        elif choice == "6":
            break
        else:
            print("❌ Invalid input. Please try again.")


# ============================================================
#  TEACHER MANAGEMENT
# ============================================================

def manage_teachers():
    filename = "teachers.json"
    teachers = load_data(filename)

    while True:
        print("\n-------------------------------")
        print("👩‍🏫 TEACHER MANAGEMENT MENU")
        print("-------------------------------")
        print("1️⃣  Add Teacher")
        print("2️⃣  View All Teachers")
        print("3️⃣  Edit Teacher Info")
        print("4️⃣  Delete Teacher")
        print("5️⃣  Back to Main Menu")
        choice = input("\n👉 Enter your choice: ")

        if choice == "1":
            name = input("Name: ").title()
            subject = input("Subject: ").title()
            contact = input("Contact: ")
            teachers.append({"name": name, "subject": subject, "contact": contact})
            save_data(filename, teachers)
            print(f"✅ Teacher '{name}' added successfully!")

        elif choice == "2":
            if not teachers:
                print("⚠️ No teacher records found.")
            for t in teachers:
                print(f"• {t['name']} | {t['subject']} | 📞 {t['contact']}")

        elif choice == "3":
            name = input("Enter teacher name to edit: ").title()
            for t in teachers:
                if t["name"] == name:
                    t["subject"] = input("New Subject: ") or t["subject"]
                    t["contact"] = input("New Contact: ") or t["contact"]
                    save_data(filename, teachers)
                    print("✅ Record updated successfully!")
                    break
            else:
                print("❌ Teacher not found.")

        elif choice == "4":
            name = input("Enter teacher name to delete: ").title()
            updated = [t for t in teachers if t["name"] != name]
            if len(updated) < len(teachers):
                save_data(filename, updated)
                teachers = updated
                print("🗑️ Teacher deleted!")
            else:
                print("❌ No teacher found.")

        elif choice == "5":
            break
        else:
            print("❌ Invalid choice. Try again.")


# ============================================================
#  LIBRARY MANAGEMENT
# ============================================================

def manage_books():
    filename = "books.json"
    books = load_data(filename)

    while True:
        print("\n-------------------------------")
        print("📚 LIBRARY MANAGEMENT MENU")
        print("-------------------------------")
        print("1️⃣  Add Book")
        print("2️⃣  View All Books")
        print("3️⃣  Search Book")
        print("4️⃣  Delete Book")
        print("5️⃣  Back to Main Menu")
        choice = input("\n👉 Enter your choice: ")

        if choice == "1":
            title = input("Title: ").title()
            author = input("Author: ").title()
            copies = input("Copies: ")
            books.append({"title": title, "author": author, "copies": copies})
            save_data(filename, books)
            print(f"✅ Book '{title}' added to library!")

        elif choice == "2":
            if not books:
                print("⚠️ No books found.")
            for b in books:
                print(f"• {b['title']} by {b['author']} ({b['copies']} copies)")

        elif choice == "3":
            query = input("Search by title or author: ").lower()
            found = [b for b in books if query in b["title"].lower() or query in b["author"].lower()]
            if found:
                for b in found:
                    print(f"• {b['title']} by {b['author']} ({b['copies']} copies)")
            else:
                print("❌ No books matched your search.")

        elif choice == "4":
            title = input("Enter book title to delete: ").title()
            updated = [b for b in books if b["title"] != title]
            if len(updated) < len(books):
                save_data(filename, updated)
                books = updated
                print("🗑️ Book removed from library.")
            else:
                print("❌ Book not found.")

        elif choice == "5":
            break
        else:
            print("❌ Invalid input. Try again.")


# ============================================================
#  ATTENDANCE MANAGEMENT
# ============================================================

def manage_attendance():
    filename = "attendance.json"
    attendance = load_data(filename)
    if not isinstance(attendance, dict):
        attendance = {}

    students = load_data("students.json")
    if not students:
        print("⚠️ No students found. Add students first.")
        return

    today = str(date.today())
    print(f"\n🕒 Mark Attendance for {today}")

    if today not in attendance:
        attendance[today] = {}

    for s in students:
        name = s["name"]
        roll = s["roll"]
        status = input(f"{name} (Present/Absent): ").capitalize()
        if status not in ["Present", "Absent"]:
            status = "Absent"
        attendance[today][roll] = {"name": name, "status": status}

    save_data(filename, attendance)
    print("✅ Attendance saved successfully!")


# ============================================================
#  MAIN MENU
# ============================================================

def main_menu():
    while True:
        print("\n=======================================")
        print("🎓 SCHOOL MANAGEMENT SYSTEM - MAIN MENU")
        print("=======================================")
        print("1️⃣  Manage Students")
        print("2️⃣  Manage Teachers")
        print("3️⃣  Manage Library")
        print("4️⃣  Manage Attendance")
        print("5️⃣  Exit Program")
        choice = input("\n👉 Enter your choice: ")

        if choice == "1":
            manage_students()
        elif choice == "2":
            manage_teachers()
        elif choice == "3":
            manage_books()
        elif choice == "4":
            manage_attendance()
        elif choice == "5":
            print("\n👋 Thank you for using School Management System!")
            break
        else:
            print("⚠️ Invalid choice. Try again.")


# ============================================================
#  ENTRY POINT
# ============================================================

if __name__ == "__main__":
    main_menu()
