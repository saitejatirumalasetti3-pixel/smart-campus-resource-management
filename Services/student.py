import pandas as pd
import os

FILE_NAME = r"C:\smart_campus_project\data\students.csv"

def add_student():
    student_id = input("Enter Student ID: ")
    name = input("Enter Name: ")
    department = input("Enter Department: ")
    year = input("Enter Year: ")
    email = input("Enter Email: ")
    phone = input("Enter Phone: ")

    new_student = {
        "Student_ID": student_id,
        "Name": name,
        "Department": department,
        "Year": year,
        "Email": email,
        "Phone": phone
    }

    if os.path.exists(FILE_NAME):
        df = pd.read_csv(FILE_NAME)
    else:
        df = pd.DataFrame(columns=new_student.keys())

    df.loc[len(df)] = new_student
    df.to_csv(FILE_NAME, index=False)
    print("\nStudent Added Successfully!\n")

def view_students():
    try:
        df = pd.read_csv(FILE_NAME)
        if df.empty:
            print("No Students Found.")
        else:
            print("\nStudent Records")
            print(df)
    except FileNotFoundError:
        print("CSV File Not Found.")

def search_student():
    student_id = input("Enter Student ID: ")
    df = pd.read_csv(FILE_NAME)
    student = df[df["Student_ID"] == student_id]
    if student.empty:
        print("Student Not Found.")
    else:
        print(student)

def update_student():
    student_id = input("Enter Student ID to Update: ")
    df = pd.read_csv(FILE_NAME)
    index = df[df["Student_ID"] == student_id].index
    if len(index) == 0:
        print("Student Not Found.")
        return
    print("\nLeave blank if no changes.\n")

    name = input("New Name: ")
    department = input("New Department: ")
    year = input("New Year: ")
    email = input("New Email: ")
    phone = input("New Phone: ")

    if name:
        df.loc[index, "Name"] = name
    if department:
        df.loc[index, "Department"] = department
    if year:
        df.loc[index, "Year"] = year
    if email:
        df.loc[index, "Email"] = email
    if phone:
        df.loc[index, "Phone"] = phone
    df.to_csv(FILE_NAME, index=False)
    print("\nStudent Updated Successfully!\n")

def delete_student():
    student_id = input("Enter Student ID to Delete: ")
    df = pd.read_csv(FILE_NAME)
    if student_id not in df["Student_ID"].values:
        print("Student Not Found.")
        return
    df.drop(df[df["Student_ID"] == student_id].index,inplace=True)
    df.to_csv(FILE_NAME, index=False)
    print("\nStudent Deleted Successfully!\n")

def student_menu():
    while True:
        print("\n Student Management Menu \n")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter Choice: ")
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Thank You!")
            break
        else:
            print("Invalid Choice.")


if __name__ == "__main__":
    student_menu()



