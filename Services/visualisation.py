import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os

STUDENT_FILE = r"C:\smart_campus_project\data\students.csv"
ASSET_FILE = r"C:\smart_campus_project\data\assets.csv"
COMPLAINT_FILE = r"C:\smart_campus_project\data\complaints.csv"

CHART_FOLDER = r"C:\smart_campus_project\charts"
if not os.path.exists(CHART_FOLDER):
    os.makedirs(CHART_FOLDER)

def student_department_chart():
    df = pd.read_csv(STUDENT_FILE)
    plt.figure(figsize=(8,5))
    df["Department"].value_counts().plot(kind="bar")
    plt.title("Department Wise Students")
    plt.xlabel("Department")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(os.path.join(CHART_FOLDER, "student_department_bar.png"))
    plt.show()

def asset_status_chart():
    df = pd.read_csv(ASSET_FILE)
    plt.figure(figsize=(7,7))
    df["Status"].value_counts().plot(
        kind="pie",
        autopct="%1.1f%%"
    )
    plt.ylabel("")
    plt.title("Asset Status")
    plt.tight_layout()
    plt.savefig(os.path.join(CHART_FOLDER, "asset_status_pie.png"))
    plt.show()

def complaint_line_chart():
    df = pd.read_csv(COMPLAINT_FILE)
    df["Complaint_Date"] = pd.to_datetime(df["Complaint_Date"])
    df["Month"] = df["Complaint_Date"].dt.month_name()
    monthly = df["Month"].value_counts()
    monthly = monthly.sort_index()
    plt.figure(figsize=(10,5))
    plt.plot(
        monthly.index,
        monthly.values,
        marker="o"
    )
    plt.xticks(rotation=45)
    plt.title("Monthly Complaint Trend")
    plt.xlabel("Month")
    plt.ylabel("Complaints")
    plt.tight_layout()
    plt.savefig(os.path.join(CHART_FOLDER, "complaint_line.png"))
    plt.show()

def student_year_histogram():
    df = pd.read_csv(STUDENT_FILE)
    plt.figure(figsize=(7,5))
    plt.hist(df["Year"], bins=4)
    plt.title("Student Year Distribution")
    plt.xlabel("Year")
    plt.ylabel("Students")
    plt.tight_layout()
    plt.savefig(os.path.join(CHART_FOLDER, "student_histogram.png"))
    plt.show()

def complaint_heatmap():
    df = pd.read_csv(COMPLAINT_FILE)
    table = pd.crosstab(
        df["Complaint_Type"],
        df["Status"]
    )
    plt.figure(figsize=(8,6))
    sns.heatmap(
        table,
        annot=True,
        cmap="Blues"
    )
    plt.title("Complaint Type vs Status")
    plt.tight_layout()
    plt.savefig(os.path.join(CHART_FOLDER, "complaint_heatmap.png"))
    plt.show()

def visualisation_menu():
    while True:
        print("\n  DATA VISUALIZATION MENU \n")
        print("1. Student Department Bar Chart")
        print("2. Asset Status Pie Chart")
        print("3. Complaint Line Chart")
        print("4. Student Histogram")
        print("5. Complaint Heatmap")
        print("6. Exit")

        choice = input("Enter Choice : ")
        if choice == "1":
            student_department_chart()
        elif choice == "2":
            asset_status_chart()
        elif choice == "3":
            complaint_line_chart()
        elif choice == "4":
            student_year_histogram()
        elif choice == "5":
            complaint_heatmap()
        elif choice == "6":
            break
        else:
            print("Invalid Choice")


if __name__ == "__main__":
    visualisation_menu()
