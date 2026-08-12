import pandas as pd
STUDENT_FILE = r"C:\smart_campus_project\data\students.csv"
ASSET_FILE = r"C:\smart_campus_project\data\assets.csv"
COMPLAINT_FILE = r"C:\smart_campus_project\data\complaints.csv"

def student_analysis():
    df = pd.read_csv(STUDENT_FILE)
    print("\n STUDENT ANALYTICS \n")
    print("Total Students :", len(df))
    print("\nDepartment Wise Students")
    print(df["Department"].value_counts())
    print("\nYear Wise Students")
    print(df["Year"].value_counts())

def asset_analysis():
    df = pd.read_csv(ASSET_FILE)
    print("\n ASSET ANALYTICS \n")
    print("Total Assets :", len(df))
    print("\nCategory Wise Assets")
    print(df["Category"].value_counts())
    print("\nStatus Wise Assets")
    print(df["Status"].value_counts())
    print("\nLab Wise Assets")
    print(df["Lab"].value_counts())

def complaint_analysis():
    df = pd.read_csv(COMPLAINT_FILE)
    print("\n COMPLAINT ANALYTICS \n")
    print("Total Complaints :", len(df))
    print("\nComplaint Status")
    print(df["Status"].value_counts())
    print("\nComplaint Types")
    print(df["Complaint_Type"].value_counts())
    df["Complaint_Date"] = pd.to_datetime(df["Complaint_Date"])
    df["Month"] = df["Complaint_Date"].dt.month_name()
    print("\nMonthly Complaints")
    print(df["Month"].value_counts())

def overall_report():
    student_analysis()
    asset_analysis()
    complaint_analysis()

def analytics_menu():
    while True:
        print("\n ANALYTICS MENU \n")
        print("1. Student Analytics")
        print("2. Asset Analytics")
        print("3. Complaint Analytics")
        print("4. Overall Report")
        print("5. Exit")
        choice = input("Enter Choice : ")
        if choice == "1":
            student_analysis()
        elif choice == "2":
            asset_analysis()
        elif choice == "3":
            complaint_analysis()
        elif choice == "4":
            overall_report()
        elif choice == "5":
            break
        else:
            print("Invalid Choice")


if __name__ == "__main__":
    analytics_menu()
