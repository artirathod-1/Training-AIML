import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error


df = pd.read_csv("employee_salary_dataset.csv")
df = df.dropna().drop_duplicates()
df = df[df['Monthly_Salary'] >= 0]
df.to_csv("Cleaned_employee_salary_dataset.csv", index=False)
print("Shape of the dataset:", df.shape)

#Data Analysis
print("Maximum Salary:", df['Monthly_Salary'].max())
print("Minimum Salary:", df['Monthly_Salary'].min())
print("Average Salary:", df['Monthly_Salary'].mean())
print("Average Experience:", df['Experience_Years'].mean())
print("\nAverage Salary by Department:\n", df.groupby('Department')['Monthly_Salary'].mean())

print("\nDepartments:", df['Department'].unique())
print("Education Levels:", df['Education_Level'].unique())
print("Cities:", df['City'].unique())

features = ['Department', 'Experience_Years', 'Education_Level']
target = 'Monthly_Salary'

X = df[features]
y = df[target]

X = pd.get_dummies(X, columns=['Department', 'Education_Level'])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)
error = mean_absolute_error(y_test, predictions)

print(f"\nAverage Prediction Error (MAE): ₹{error:.2f}")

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