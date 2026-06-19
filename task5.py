import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import norm
data = {
    'Age': [25,30,45,50,35,60,40,55,28,48],
    'BloodPressure': [120,125,140,145,130,150,135,148,122,142],
    'Glucose': [90,95,180,200,110,220,160,210,100,190],
    'ExerciseHours': [5,4,1,0,3,0,2,1,4,1],
    'Diabetes': [0,0,1,1,0,1,1,1,0,1]
}
df = pd.DataFrame(data)

print("Dataset:\n")
print(df)
# 1. Probability of Diabetes
prob_diabetes = df['Diabetes'].mean()

print("\nProbability of Diabetes:")
print(round(prob_diabetes,2))
# 2. Conditional Probability
# P(Diabetes | High Glucose)
high_glucose = df[df['Glucose'] > 140]

conditional_prob = high_glucose['Diabetes'].mean()

print("\nProbability of Diabetes if Glucose is High:")
print(round(conditional_prob,2))
# 3. Correlation:
# Age vs Blood Pressure
corr_age_bp = df['Age'].corr(df['BloodPressure'])
print("\nCorrelation (Age vs Blood Pressure):")
print(round(corr_age_bp,2))
# 4. Exercise vs Glucose
corr_ex_glucose = df['ExerciseHours'].corr(df['Glucose'])

print("\nCorrelation (Exercise vs Glucose):")
print(round(corr_ex_glucose,2))

# 5. Distribution of Glucose
plt.figure(figsize=(8,5))
sns.histplot(df['Glucose'], kde=True)

mean = df['Glucose'].mean()
std = df['Glucose'].std()

xmin, xmax = plt.xlim()
x = np.linspace(xmin, xmax, 100)
p = norm.pdf(x, mean, std)

plt.plot(x, p)
plt.title("Normal Distribution of Glucose")
plt.show()
# 6. Heatmap
plt.figure(figsize=(8,6))
sns.heatmap(df.corr(),
            annot=True,
            cmap='coolwarm')

plt.title("Correlation Heatmap")
plt.show()
