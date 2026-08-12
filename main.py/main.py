import student
import asset
import complaints
import analysis
import visualisation
import EDA
from pathlib import Path
import subprocess
import sys

BASE_DIR = Path(__file__).resolve().parent

def main():
    while True:
        print("\n")
        print(" SMART CAMPUS MANAGEMENT SYSTEM")
        print("\n")
        print("1. Student Management")
        print("2. Asset Management")
        print("3. Complaint Management")
        print("4. Analytics")
        print("5. visualisation")
        print("6. Exploratory Data Analysis")
        print("7. Machine Learning")

        choice = input("\nEnter your choice: ")
        if choice == "1":
            student.student_menu()
        elif choice == "2":
            asset.asset_menu()
        elif choice == "3":
            complaints.complaint_menu()
        elif choice == "4":
            analysis.analytics_menu()
        elif choice == "5":
            visualisation.visualisation_menu()
        elif choice == "6":
            EDA.eda_menu()
        elif choice == "7":
            subprocess.run([sys.executable, str(BASE_DIR / "ML" / "train_model.py")])
        else:
            print("\nInvalid Choice. Please try again.")

if __name__ == "__main__":
    main()
