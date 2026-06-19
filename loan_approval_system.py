import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# 1. Collection of Data
df = pd.read_csv(r"C:\Users\acer\Downloads\loan_cleaned.csv")

print("Dataset Loaded Successfully")
print(df.head())

# 2. Separate X and Y
X = df[['Age', 'Income', 'CreditScore']]
y = df['Loan_Status']

# Handle Missing Values
X = X.fillna(X.mean())

# Convert Target Variable
y = y.astype(str).str.strip()
y = y.map({'Approved': 1, 'Rejected': 0})

# Remove invalid rows if any
mask = y.notna()
X = X[mask]
y = y[mask].astype(int)

print("\nFeatures (X):")
print(X.head())

print("\nTarget (Y):")
print(y.head())

# 3. Split Data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\nTraining Data Size:", X_train.shape)
print("Testing Data Size:", X_test.shape)

# 4. Model Selection and Creation
model = LogisticRegression(max_iter=1000)

print("\nModel Created Successfully")

# 5. Train Model
model.fit(X_train, y_train)

print("Model Training Completed")

# 6. Test (Prediction) Model
y_pred = model.predict(X_test)

print("\nPredicted Values:")
print(y_pred[:10])

# 7. Evaluate Model
accuracy = accuracy_score(y_test, y_pred)

print("\nAccuracy:", accuracy)

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# 8. Visualization
plt.figure(figsize=(6,4))
plt.scatter(df['CreditScore'], df['Income'])
plt.xlabel("Credit Score")
plt.ylabel("Income")
plt.title("Credit Score vs Income")
plt.show()
df.to_csv("loan_cleaned.csv",index=False)

