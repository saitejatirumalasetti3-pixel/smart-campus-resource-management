import pandas as pd

STUDENT_FILE = r"C:\smart_campus_project\data\students.csv"
ASSET_FILE = r"C:\smart_campus_project\data\assets.csv"
COMPLAINT_FILE = r"C:\smart_campus_project\data\complaints.csv"

def student_eda():
    print("\n STUDENT EDA \n")
    df = pd.read_csv(STUDENT_FILE)
    print("First 5 Records")
    print(df.head())
    print("\nDataset Information")
    print(df.info())
    print("\nSummary Statistics")
    print(df.describe(include="all"))
    print("\nMissing Values")
    print(df.isnull().sum())
    print("\nDuplicate Records")
    print(df.duplicated().sum())

def asset_eda():
    print("\n ASSET EDA \n")
    df = pd.read_csv(ASSET_FILE)
    print(df.head())
    print("\nMissing Values")
    print(df.isnull().sum())
    print("\nDuplicate Records")
    print(df.duplicated().sum())
    print("\nSummary")
    print(df.describe(include="all"))

def complaint_eda():
    print("\n COMPLAINT EDA \n")
    df = pd.read_csv(COMPLAINT_FILE)
    print(df.head())
    print("\nMissing Values")
    print(df.isnull().sum())
    print("\nDuplicate Records")
    print(df.duplicated().sum())
    print("\nSummary")
    print(df.describe(include="all"))

def clean_data():
    print("\nCleaning Complaint Dataset...")
    df = pd.read_csv(COMPLAINT_FILE)
    df = df.drop_duplicates()
    df.fillna("Unknown", inplace=True)
    df.to_csv("complaints_cleaned.csv", index=False)
    print("Cleaned dataset saved as complaints_cleaned.csv")

def eda_menu():
    while True:
        print("\n EDA Menu \n")
        print("1. Student EDA")
        print("2. Asset EDA")
        print("3. Complaint EDA")
        print("4. Clean Complaint Dataset")
        print("5. Exit")

        choice = input("Enter Choice: ")
        if choice == "1":
            student_eda()
        elif choice == "2":
            asset_eda()
        elif choice == "3":
            complaint_eda()
        elif choice == "4":
            clean_data()
        elif choice == "5":
            break
        else:
            print("Invalid Choice")


if __name__ == "__main__":
    eda_menu()
