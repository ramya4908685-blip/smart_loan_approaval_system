import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split

# Create Dataset
data = {
    'Gender':['Male','Female','Male','Female','Male',
              'Female','Male','Female','Male','Female'],
    'Study_Hours':[5,3,6,2,4,7,None,1,3,5],
    'Attendance':[90,80,95,70,85,98,88,None,75,92],
    'Math_Marks':[85,70,92,60,78,95,82,55,68,88],
    'Science_Marks':[88,75,90,65,80,96,84,58,70,90],
    'Performance':['Good','Average','Good','Poor',
                   'Average','Good','Good','Poor',
                   'Average','Good']
}

df = pd.DataFrame(data)

print("Original Dataset")
print(df)

# 1. Handling Missing Values
print("Missing Value Before Cleaning:")
print(df.isnull().sum())
df['Study_Hours'] = df['Study_Hours'].fillna(df['Study_Hours'].mean())
df['Attendance'] = df['Attendance'].fillna(df['Attendance'].mean())
print("Missing Value After Cleaning:")
print(df.isnull().sum())
# 2. Encoding Categorical Data
le = LabelEncoder()

df['Gender'] = le.fit_transform(df['Gender'])
df['Performance'] = le.fit_transform(df['Performance'])
print("\nEncoded Dataset:")
print(df.head)


# 3. Feature Engineering
df['Average_Marks'] = (
    df['Math_Marks'] + df['Science_Marks']
) / 2
print("\nFeature Engineering :")
print(df[['Math_Marks','Science_Marks','Average_Marks']])

# 4. Feature Selection
X = df[['Gender','Study_Hours','Attendance',
        'Math_Marks','Science_Marks',
        'Average_Marks']]

y = df['Performance']
print("\nFeature Selection(x) ")
print(X)
print("\nTarget Variable(y):")
print(y)

# 5. Feature Scaling
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
print("\nScaled Feature:")
print(X_scaled)
# 6. Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

print("\nTraining Data Shape:", X_train.shape)
print("Testing Data Shape:", X_test.shape)

print("\nPrepared Dataset")
print(df)

