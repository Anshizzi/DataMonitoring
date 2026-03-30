#Aim : Handled missing values, type conversion, and duplicate removal

import pandas as pd

import matplotlib.pyplot as plt
import seaborn as sns

# Optional: make plots prettier
sns.set_style("whitegrid")

df = pd.read_csv('data.csv')

# cleaning the data
df.dropna(inplace = True)
df['date'] = pd.to_datetime(df['date'])

# removing the duplicates
df.drop_duplicates(inplace = True)

# saving the cleaned data
df.to_csv('cleaned_data.csv', index=False)

#metrics : Aggregation + Grouping
total_sales = df['sales'].sum()
average_sales = df['sales'].mean()

sales_by_region = df.groupby('region')['sales'].sum()

print(f'Total Sales: {total_sales}')
print(f'Average Sales: {average_sales}')
print(f'Sales by Region: {sales_by_region}')

# anomaly detection
mean = df['sales'].mean()
std = df['sales'].std()

threshold = 2 #std deviation multiplier

df['anomaly'] = df['sales'].apply(
    lambda x: "Yes" if abs(x - mean) > threshold * std else "No"
)

# data visualization using matplotlib
import matplotlib.pyplot as plt

# sales over time
plt.figure(figsize=(10,5))
df.groupby('date')['sales'].sum().plot()
plt.title('Sales Over Time')
plt.savefig("sales_vs_time.png")

# sales by region
plt.figure(figsize=(10,5))
sales_by_region.plot(kind='bar')
plt.title('Sales by Region')
plt.savefig("sales_by_region.png")

#saving the anomaly output
df.to_csv('anomaly_output.csv', index=False)

#highlighting anomalies in graph
plt.figure(figsize=(10,5))

#normal pts
normal = df[df['anomaly'] == 'No']
plt.plot(normal['date'], normal['sales'], label = 'Normal')

#anomalies
anomalies = df[df['anomaly'] == 'Yes']
plt.scatter(anomalies['date'], anomalies['sales'], color='red', s=100, label='Anomaly')

plt.title('Sales with Anomalies')
plt.legend()
plt.savefig("sales_with_anomalies.png")

# next
max_sale = df['sales'].max()
min_sale = df['sales'].min()

print(f"Max Sale: {max_sale}")
print(f"Min Sale: {min_sale}")

# final ans printing
print(f"Total Sales: {total_sales}")
print(f"Average Sales: {average_sales}")
print(f"Sales by Region: {sales_by_region}")
print(f"Max Sale: {max_sale}")
print(f"Min Sale: {min_sale}")

print("\n Sales by Regions:")
for region, sales in sales_by_region.items():
    print(f"{region}: {sales}")