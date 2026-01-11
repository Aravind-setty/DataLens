import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set visual style
sns.set_theme(style="whitegrid")

def load_and_clean_data(filepath):
    """Load dataset and perform basic cleaning."""
    print("--- Loading and Cleaning Data ---")
    df = pd.read_csv(filepath)
    
    # 1. Handle missing values
    # In our sample data, 'Quantity' has some NaNs. We'll fill them with the median.
    df['Quantity'] = df['Quantity'].fillna(df['Quantity'].median())
    
    # 2. Correct data types
    df['Date'] = pd.to_datetime(df['Date'])
    
    # 3. Recalculate TotalPrice if Quantity was missing
    df['TotalPrice'] = df['Quantity'] * df['UnitPrice']
    
    print(f"Data Loaded. Shape: {df.shape}")
    print(df.info())
    return df

def perform_analysis(df):
    """Perform aggregations and transformations."""
    print("\n--- Performing Data Analysis ---")
    
    # 1. Aggregation: Sales by Category
    category_sales = df.groupby('Category')['TotalPrice'].sum().sort_values(ascending=False)
    
    # 2. Aggregation: Monthly Sales Trend
    df['Month'] = df['Date'].dt.to_period('M')
    monthly_sales = df.groupby('Month')['TotalPrice'].sum()
    
    # 3. Top Products
    top_products = df.groupby('Product')['Quantity'].sum().nlargest(10)
    
    print("\nTotal Sales by Category:")
    print(category_sales)
    
    return category_sales, monthly_sales, top_products

def create_visualizations(df, category_sales, monthly_sales, top_products):
    """Create and save visualizations."""
    print("\n--- Creating Visualizations ---")
    
    if not os.path.exists('output'):
        os.makedirs('output')

    # Figure 1: Sales by Category (Bar Chart)
    plt.figure(figsize=(10, 6))
    category_sales.plot(kind='bar', color='skyblue', edgecolor='black')
    plt.title('Total Sales by Category', fontsize=15)
    plt.xlabel('Category', fontsize=12)
    plt.ylabel('Total Revenue ($)', fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('output/sales_by_category.png')
    plt.close()

    # Figure 2: Monthly Sales Trend (Line Chart)
    plt.figure(figsize=(12, 6))
    monthly_sales.plot(kind='line', marker='o', linestyle='-', color='green')
    plt.title('Monthly Sales Trend (2023)', fontsize=15)
    plt.xlabel('Month', fontsize=12)
    plt.ylabel('Total Revenue ($)', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.savefig('output/monthly_sales_trend.png')
    plt.close()

    # Figure 3: Top 10 Products by Quantity (Horizontal Bar)
    plt.figure(figsize=(10, 6))
    top_products.sort_values().plot(kind='barh', color='salmon')
    plt.title('Top 10 Products by Quantity Sold', fontsize=15)
    plt.xlabel('Quantity', fontsize=12)
    plt.ylabel('Product', fontsize=12)
    plt.tight_layout()
    plt.savefig('output/top_products.png')
    plt.close()

    print("Visualizations saved in the 'output/' directory.")

def main():
    data_file = 'data/sales_data.csv'
    
    if not os.path.exists(data_file):
        print(f"Error: {data_file} not found. Run 'scripts/generate_data.py' first.")
        return

    df = load_and_clean_data(data_file)
    category_sales, monthly_sales, top_products = perform_analysis(df)
    create_visualizations(df, category_sales, monthly_sales, top_products)
    
    print("\nDataLens Project Execution Completed Successfully!")

if __name__ == "__main__":
    main()
