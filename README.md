
# Online Retail Data Analysis

## Project Overview

This project performs:

- Data Cleaning
- Data Wrangling
- Exploratory Data Analysis (EDA)
- Data Visualization

on an Online Retail dataset using Python.

The goal is to analyze customer purchasing behavior, sales trends, top-selling products, and country-wise sales performance.



# Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook



# Dataset Features

The dataset contains:

- Invoice Number
- Product Code
- Product Description
- Quantity
- Invoice Date
- Unit Price
- Customer ID
- Country



# Project Structure

Online-Retail-Analysis
│
├── data
│   └── online_retail_dataset.csv
│
├── notebooks
│   └── online_retail_analysis.ipynb
│
├── output
│   ├── cleaned_online_retail.csv
│   ├── top_products.png
│   ├── monthly_sales.png
│   ├── country_sales.png
│   ├── top_customers.png
│   └── heatmap.png
│
├── src
│   └── online_retail_analysis.py
│
├── README.md
├── requirements.txt
└── .gitignore




# Key Features

## Data Cleaning

* Handled missing values
* Removed duplicates
* Converted data types
* Standardized text values

## Feature Engineering

* Created MonthYear column
* Calculated TotalPrice

## Exploratory Data Analysis

* Top-selling products
* Monthly revenue trends
* Country-wise sales distribution
* Top customer spending analysis

## Visualization

* Bar charts
* Line charts
* Correlation heatmap


# Visualizations

## Top Selling Products

![Top Products](output/top_products.png)


## Monthly Revenue Trend

![Monthly Sales](output/monthly_sales.png)



## Country-wise Sales

![Country Sales](output/country_sales.png)



## Top Customers

![Top Customers](output/top_customers.png)



## Correlation Heatmap

![Heatmap](output/heatmap.png)



# How To Run

## Clone Repository


git clone https://github.com/yourusername/Online-Retail-Analysis.git


## Move Into Project


cd Online-Retail-Analysis


## Create Virtual Environment


python -m venv venv


## Activate Virtual Environment

### Windows


venv\Scripts\activate


## Install Required Libraries


pip install -r requirements.txt


## Run Python Script


python src/online_retail_analysis.py



# Outputs

The project generates:

* Cleaned Dataset CSV
* Top Products Visualization
* Monthly Sales Trend
* Country-wise Sales Analysis
* Top Customer Analysis
* Correlation Heatmap

All outputs are stored in:

output/



# Conclusion

This project demonstrates:

* Data preprocessing
* Exploratory data analysis
* Visualization techniques
* Business insight generation

using Python-based Data Analytics tools.


