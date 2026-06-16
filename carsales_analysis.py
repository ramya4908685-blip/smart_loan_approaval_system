# Task-4
# car sales analysis using Data visualization
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from bokeh.plotting import figure, show
from bokeh.io import output_file
import plotly.express as px
# Generate Sample Car Sales Data
np.random.seed(10)

cars = ['Toyota', 'Honda', 'Hyundai', 'Maruti', 'Tata']
years = np.random.choice([2021, 2022, 2023, 2024], 100)

df = pd.DataFrame({
    'Company': np.random.choice(cars, 100),
    'Year': years,
    'Units_Sold': np.random.randint(50, 500, 100),
    'Revenue': np.random.randint(500000, 5000000, 100)
})

# Save CSV
df.to_csv("car_sales.csv", index=False)
# Read CSV

data = pd.read_csv("car_sales.csv")

print("FIRST 5 ROWS")
print(data.head())

print("\nDATASET INFO")
print(data.info())
print("\nMISSING VALUES")
print(data.isnull().sum())
# Data Cleaning
data.drop_duplicates(inplace=True)
data['Company'] = data['Company'].str.strip()
# EDA
print("\nTOTAL SALES")
print(data['Units_Sold'].sum())

print("\nAVERAGE SALES")
print(data['Units_Sold'].mean())

print("\nTOTAL REVENUE")
print(data['Revenue'].sum())
# MATPLOTLIB CHARTS
company_sales = data.groupby('Company')['Units_Sold'].sum()

plt.figure(figsize=(7,5))
plt.bar(company_sales.index, company_sales.values)
plt.title("Company Wise Sales")
plt.xlabel("Company")
plt.ylabel("Units Sold")
plt.show()

plt.figure(figsize=(7,5))
plt.pie(company_sales.values,
        labels=company_sales.index,
        autopct='%1.1f%%')
plt.title("Sales Share")
plt.show()
# SEABORN CHARTS
plt.figure(figsize=(7,5))
sns.countplot(x='Company', data=data)
plt.title("Number of Records per Company")
plt.show()

plt.figure(figsize=(7,5))
sns.boxplot(x='Company', y='Units_Sold', data=data)
plt.title("Units Sold Distribution")
plt.show()
# BOKEH CHARTS
output_file("bokeh_bar.html")

p1 = figure(x_range=list(company_sales.index),
            title="Bokeh Company Sales",
            height=400,
            width=600)

p1.vbar(x=list(company_sales.index),
        top=list(company_sales.values),
        width=0.5)

show(p1)

year_sales = data.groupby('Year')['Units_Sold'].sum()

p2 = figure(title="Year Wise Sales",
            height=400,
            width=600)

p2.line(list(year_sales.index),
        list(year_sales.values),
        line_width=2)

show(p2)
# PLOTLY CHARTS

fig1 = px.bar(
    data,
    x='Company',
    y='Units_Sold',
    title='Plotly Company Sales'
)
fig1.show()

fig2 = px.scatter(
    data,
    x='Units_Sold',
    y='Revenue',
    color='Company',
    title='Units Sold vs Revenue'
)
fig2.show()
# Business Insights
print("\nBUSINESS INSIGHTS")
print("1. Company-wise sales comparison completed.")
print("2. Revenue relationship with sales identified.")
print("3. Year-wise sales trend analyzed.")
print("4. Market share of each company visualized.")
print("5. Sales distribution across companies analyzed.")


