# 📈 Sales Data Analysis and Forecasting

## Overview

This project provides a comprehensive analysis of sales data, identifying key performance indicators, top-selling products, and seasonal trends. It concludes with a short-term sales forecast using a time-series model.

This project was developed using **Python** and standard data science libraries, demonstrating skills in data cleaning, exploratory data analysis (EDA), visualization, and predictive modeling.

## 📊 Key Findings

* **Top Revenue Drivers:** The **Macbook Pro Laptop** and **iPhone** are the highest revenue-generating products.
* **Seasonal Peak:** Sales show a clear and significant peak in the month of **December**, indicating strong holiday/year-end demand.
* **Sales Forecast:** The model predicts a **slow, steady growth** in total sales over the next three months.

## 📁 Project Structure

The repository is structured as follows:
sales-data-analysis/
├── data/
│   └── Sales Data.csv        # The raw sales data used for the analysis.
├── outputs/
│   ├── monthly_sales.png     # Line plot showing the monthly sales trend.
│   ├── top_5_products_bar_chart.png # Bar chart of the top revenue products.
│   └── sales_forecast_line_chart.png # Visualization of the historical sales vs. 3-month forecast.
└── analysis.py               # The main Python script containing data cleaning, analysis, and visualization logic.


## 🚀 How to Run the Analysis

To run this project locally, you need a Python environment with the required packages installed.

### Prerequisites

You can install all necessary packages using `pip`:

```bash
pip install pandas matplotlib statsmodels
Execution
Clone the repository:

Bash

git clone [https://github.com/Ayushlovestechnology/sales-data-analysis.git](https://github.com/Ayushlovestechnology/sales-data-analysis.git)
cd sales-data-analysis
Run the analysis script:

Bash

python analysis.py
The script will print the key findings to the console and save all generated charts to the outputs/ directory.

🛠️ Tools and Technologies
Python 3.x

pandas (Data manipulation and cleaning)

matplotlib (Data visualization)

statsmodels (Time-series forecasting - Exponential Smoothing)
