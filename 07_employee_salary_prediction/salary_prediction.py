import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


df = pd.read_csv("07_Employee_Salary_Prediction/Data/raw/employee_salary_dataset.csv")
df = df.dropna().drop_duplicates()
df = df[df['Monthly_Salary'] >= 0]
df.to_csv("07_Employee_Salary_Prediction/Data/processed/Cleaned_employee_salary_dataset.csv", index=False)
print("Shape of the dataset:", df.shape)

print("Maximum Salary:", df['Monthly_Salary'].max())
print("Minimum Salary:", df['Monthly_Salary'].min())
print("Average Salary:", df['Monthly_Salary'].mean())
print("Average Experience:", df['Experience_Years'].mean())
print("\nAverage Salary by Department:\n", df.groupby('Department')['Monthly_Salary'].mean())

features = ['EmployeeID', 'Name', 'Department', 'Experience_Years', 'Education_Level', 'Age', 'Gender', 'City']
target = 'Monthly_Salary'

X = df[features]
y = df[target]

X = pd.get_dummies(X, columns=['EmployeeID', 'Name', 'Department', 'Experience_Years', 'Education_Level', 'Age', 'Gender', 'City'])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)
mae = mean_absolute_error(y_test, predictions)
mse=mean_squared_error(y_test, predictions)
rmse=np.sqrt(mse)
r2=r2_score(y_test, predictions)

print(f"\nAverage Prediction Error (MAE): ₹{mae:.2f}")
print(f"Mean Squared Error (MSE): ₹{mse:.2f}")
print(f"Root Mean Squared Error (RMSE): ₹{rmse:.2f}")
print(f"R2 Score(Model accuracy): {r2:.2f}")

new_employee = pd.DataFrame({
    'EmployeeID': [1],
    'Name': ["John Doe"],
    'Department': ["IT"],
    'Experience_Years': [3],
    'Education_Level': ["Bachelor"],
    'Age': [25],
    'Gender': ["Male"],
    'City': ["New York"],
    'Monthly_Salary': [50000]
})

new_employee_encoded = pd.get_dummies(new_employee,columns=['Department', 'Education_Level'])
new_employee_final = new_employee_encoded.reindex(columns=X_train.columns, fill_value=0)

predicted_pay = model.predict(new_employee_final)[0]

print(f"\nPredicted Monthly Salary: ₹{predicted_pay:.2f}")