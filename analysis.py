import pandas as pd

# Load the CSV file from the data folder
sales = pd.read_csv('data/sales data.csv')

# View the first 5 rows
print(sales.head())

# View column info and count missing values
print(sales.info())
print(sales.isnull().sum())

# Drop any duplicate rows
sales = sales.drop_duplicates()

# Fill missing numerical values with zero (if they exist)
num_cols = sales.select_dtypes(include='number').columns
sales[num_cols] = sales[num_cols].fillna(0)

# If you have a date column, convert it to datetime
sales['Order Date'] = pd.to_datetime(sales['Order Date'])
print(sales.info())

import matplotlib.pyplot as plt

# Group sales by month for a time-series analysis
sales['Month'] = sales['Order Date'].dt.to_period('M')
monthly_sales = sales.groupby('Month')['Sales'].sum()

# Plot monthly sales
monthly_sales.plot(kind='line', figsize=(10,5))
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("outputs/monthly_sales.png")
plt.show()

# Sum sales by product
top_products = sales.groupby('Product')['Sales'].sum().sort_values(ascending=False).head(5)

print("\nTop 5 Products by Sales:")
print(top_products)

from statsmodels.tsa.holtwinters import ExponentialSmoothing

# Prepare monthly sales as time series
monthly_sales_ts = monthly_sales.astype('float')

# Fit Holt-Winters Model
model = ExponentialSmoothing(monthly_sales_ts, trend="add", seasonal=None, initialization_method="estimated")
hw_fit = model.fit()

# Forecast next 3 months
forecast = hw_fit.forecast(3)

print("\n3-Month Sales Forecast:")
print(forecast)

import os

# Ensure the 'outputs' directory exists before saving charts
output_dir = 'outputs'
os.makedirs(output_dir, exist_ok=True)


# --- 1. Document Key Findings ---
print("\n--- Key Finding 1: Top 5 Products by Sales ---")
print(top_products)
print("Insight: Macbook Pro Laptop and iPhone are the primary revenue drivers, accounting for a large portion of total sales.")


print("\n--- Key Finding 2: Monthly Sales Trend ---")
print("Insight: The monthly sales trend shows a clear peak in December, indicating seasonal demand for these products.")


print("\n--- Key Finding 3: 3-Month Sales Forecast ---")
print(forecast)
print("Insight: The sales forecast predicts a slow, steady growth over the next three months, based on the historical trend.")


# --- 2. Save Additional Charts ---

# A. Save Top Products Bar Chart (Best Practice for Visualization)
plt.figure(figsize=(10, 6))
top_products.plot(kind='bar', color='salmon')
plt.title('Top 5 Products by Total Sales')
plt.xlabel('Product')
plt.ylabel('Total Sales (USD)')
plt.xticks(rotation=45, ha='right')
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'top_5_products_bar_chart.png'))
plt.close()
print(f"Chart saved to: {output_dir}/top_5_products_bar_chart.png")


# B. Save Sales Forecast Line Chart (Essential for Time Series)
plt.figure(figsize=(12, 6))
monthly_sales_ts.plot(label='Historical Sales', color='blue')
forecast.plot(label='Forecast', color='red', linestyle='--')
plt.title('Monthly Sales and 3-Month Forecast')
plt.xlabel('Date')
plt.ylabel('Total Sales (USD)')
plt.legend()
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'sales_forecast_line_chart.png'))
plt.close()
print(f"Chart saved to: {output_dir}/sales_forecast_line_chart.png")
