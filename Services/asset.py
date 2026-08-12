import pandas as pd
import os
FILE_NAME = r"C:\smart_campus_project\data\assets.csv"

def add_asset():
    asset_id = input("Enter Asset ID: ")
    asset_name = input("Enter Asset Name: ")
    category = input("Enter Category: ")
    lab = input("Enter Lab: ")
    purchase_date = input("Enter Purchase Date (YYYY-MM-DD): ")
    warranty = input("Enter Warranty Years: ")
    status = input("Enter Status (Working/Damaged/Under Maintenance): ")

    new_asset = {
        "Asset_ID": asset_id,
        "Asset_Name": asset_name,
        "Category": category,
        "Lab": lab,
        "Purchase_Date": purchase_date,
        "Warranty_Years": warranty,
        "Status": status
    }

    if os.path.exists(FILE_NAME):
        df = pd.read_csv(FILE_NAME)
    else:
        df = pd.DataFrame(columns=new_asset.keys())

    df.loc[len(df)] = new_asset
    df.to_csv(FILE_NAME, index=False)
    print("\nAsset Added Successfully!\n")

def view_assets():
    try:
        df = pd.read_csv(FILE_NAME)
        if df.empty:
            print("No Assets Found.")
        else:
            print(df)
    except FileNotFoundError:
        print("assets.csv not found.")

def search_asset():
    asset_id = input("Enter Asset ID: ")
    df = pd.read_csv(FILE_NAME)
    asset = df[df["Asset_ID"] == asset_id]
    if asset.empty:
        print("Asset Not Found")
    else:
        print(asset)

def update_asset():
    asset_id = input("Enter Asset ID to Update: ")
    df = pd.read_csv(FILE_NAME)
    index = df[df["Asset_ID"] == asset_id].index
    if len(index) == 0:
        print("Asset Not Found")
        return
    print("\nLeave blank to keep existing value.\n")

    asset_name = input("New Asset Name: ")
    category = input("New Category: ")
    lab = input("New Lab: ")
    purchase_date = input("New Purchase Date: ")
    warranty = input("New Warranty Years: ")
    status = input("New Status: ")

    if asset_name:
        df.loc[index, "Asset_Name"] = asset_name
    if category:
        df.loc[index, "Category"] = category
    if lab:
        df.loc[index, "Lab"] = lab
    if purchase_date:
        df.loc[index, "Purchase_Date"] = purchase_date
    if warranty:
        df.loc[index, "Warranty_Years"] = warranty
    if status:
        df.loc[index, "Status"] = status
    df.to_csv(FILE_NAME, index=False)
    print("\nAsset Updated Successfully!\n")

def delete_asset():
    asset_id = input("Enter Asset ID to Delete: ")
    df = pd.read_csv(FILE_NAME)
    if asset_id not in df["Asset_ID"].values:
        print("Asset Not Found")
        return
    df = df[df["Asset_ID"] != asset_id]
    df.to_csv(FILE_NAME, index=False)
    print("\nAsset Deleted Successfully!\n")

def asset_menu():
    while True:
        print("\n Asset Management Menu \n")
        print("1. Add Asset")
        print("2. View Assets")
        print("3. Search Asset")
        print("4. Update Asset")
        print("5. Delete Asset")
        print("6. Exit")

        choice = input("Enter Choice: ")
        if choice == "1":
            add_asset()
        elif choice == "2":
            view_assets()
        elif choice == "3":
            search_asset()
        elif choice == "4":
            update_asset()
        elif choice == "5":
            delete_asset()
        elif choice == "6":
            print("Thank You!")
            break
        else:
            print("Invalid Choice")


if __name__ == "__main__":
    asset_menu()
