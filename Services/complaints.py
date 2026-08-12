import pandas as pd
import os

FILE_NAME = r"C:\smart_campus_project\data\complaints.csv"    

def add_complaint():

    complaint_id = input("Enter Complaint ID : ")
    student_id = input("Enter Student ID : ")
    student_name = input("Enter Student Name : ")
    asset_id = input("Enter Asset ID : ")
    complaint_type = input("Enter Complaint Type : ")
    description = input("Enter Description : ")
    complaint_date = input("Enter Complaint Date (YYYY-MM-DD) : ")
    status = input("Enter Status (Open/In Progress/Resolved/Closed): ")

    new_complaint = {
        "Complaint_ID": complaint_id,
        "Student_ID": student_id,
        "Student_Name": student_name,
        "Asset_ID": asset_id,
        "Complaint_Type": complaint_type,
        "Description": description,
        "Complaint_Date": complaint_date,
        "Status": status
    }
    if os.path.exists(FILE_NAME):
        df = pd.read_csv(FILE_NAME)
    else:
        df = pd.DataFrame(columns=new_complaint.keys())
    df.loc[len(df)] = new_complaint
    df.to_csv(FILE_NAME, index=False)
    print("\nComplaint Added Successfully.\n")

def view_complaints():

    try:
        df = pd.read_csv(FILE_NAME)
        if df.empty:
            print("No Complaint Records Found.")
        else:
            print("\nComplaint Records\n")
            print(df)
    except FileNotFoundError:
        print("Complaint file not found.")

def search_complaint():

    complaint_id = input("Enter Complaint ID : ")
    df = pd.read_csv(FILE_NAME)
    complaint = df[df["Complaint_ID"] == complaint_id]
    if complaint.empty:
        print("Complaint Not Found")
    else:
        print(complaint)

def update_complaint():
    complaint_id = input("Enter Complaint ID to Update : ")
    df = pd.read_csv(FILE_NAME)
    index = df[df["Complaint_ID"] == complaint_id].index
    if len(index) == 0:
        print("Complaint Not Found")
        return
    print("\nLeave blank to keep old value.\n")

    student_id = input("New Student ID : ")
    student_name = input("New Student Name : ")
    asset_id = input("New Asset ID : ")
    complaint_type = input("New Complaint Type : ")
    description = input("New Description : ")
    complaint_date = input("New Complaint Date : ")
    status = input("New Status : ")

    if student_id:
        df.loc[index, "Student_ID"] = student_id
    if student_name:
        df.loc[index, "Student_Name"] = student_name
    if asset_id:
        df.loc[index, "Asset_ID"] = asset_id
    if complaint_type:
        df.loc[index, "Complaint_Type"] = complaint_type
    if description:
        df.loc[index, "Description"] = description
    if complaint_date:
        df.loc[index, "Complaint_Date"] = complaint_date
    if status:
        df.loc[index, "Status"] = status
    df.to_csv(FILE_NAME, index=False)
    print("\nComplaint Updated Successfully.\n")

def delete_complaint():
    complaint_id = input("Enter Complaint ID : ")
    df = pd.read_csv(FILE_NAME)
    if complaint_id not in df["Complaint_ID"].values:
        print("Complaint Not Found")
        return
    df = df[df["Complaint_ID"] != complaint_id]
    df.to_csv(FILE_NAME, index=False)
    print("\nComplaint Deleted Successfully.\n")

def complaint_status_report():
    df = pd.read_csv(FILE_NAME)
    print("\nComplaint Status Report\n")
    print(df["Status"].value_counts())

def complaint_menu():
    while True:
        print(" Complaint Management System")
        print("1. Add Complaint")
        print("2. View Complaints")
        print("3. Search Complaint")
        print("4. Update Complaint")
        print("5. Delete Complaint")
        print("6. Complaint Status Report")
        print("7. Exit")

        choice = input("Enter your choice : ")
        if choice == "1":
            add_complaint()
        elif choice == "2":
            view_complaints()
        elif choice == "3":
            search_complaint()
        elif choice == "4":
            update_complaint()
        elif choice == "5":
            delete_complaint()
        elif choice == "6":
            complaint_status_report()
        elif choice == "7":
            print("\nThank You!")
            break
        else:
            print("\nInvalid Choice")


if __name__ == "__main__":
    complaint_menu()
