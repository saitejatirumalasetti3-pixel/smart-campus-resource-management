import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report

FILE_NAME = r"C:\smart_campus_project\data\complaints.csv"
df = pd.read_csv(FILE_NAME)
print("First 5 Records")
print(df.head())
X = df[["Complaint_Type", "Asset_ID"]]
y = df["Status"]

le_type = LabelEncoder()
le_asset = LabelEncoder()
le_status = LabelEncoder()

X["Complaint_Type"] = le_type.fit_transform(X["Complaint_Type"])
X["Asset_ID"] = le_asset.fit_transform(X["Asset_ID"])
y = le_status.fit_transform(y)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("\nAccuracy :", round(accuracy * 100, 2), "%")
print("\nClassification Report\n")
print(classification_report(y_test, y_pred))
print("\nPredict Complaint Status")
complaint = input("Complaint Type : ")
asset = input("Asset ID : ")

new_data = pd.DataFrame({
    "Complaint_Type": [complaint],
    "Asset_ID": [asset]
})

new_data["Complaint_Type"] = le_type.transform(new_data["Complaint_Type"])
new_data["Asset_ID"] = le_asset.transform(new_data["Asset_ID"])

prediction = model.predict(new_data)
print(
    "\nPredicted Status :",
    le_status.inverse_transform(prediction)[0]
)
