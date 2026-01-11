import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_sample_data(filename='data/sales_data.csv'):
    np.random.seed(42)
    rows = 1000
    
    # Generate dates
    start_date = datetime(2023, 1, 1)
    dates = [start_date + timedelta(days=np.random.randint(0, 365)) for _ in range(rows)]
    
    # Generate categories and products
    categories = ['Electronics', 'Clothing', 'Home & Kitchen', 'Books', 'Sports']
    products = {
        'Electronics': ['Smartphone', 'Laptop', 'Headphones', 'Smartwatch'],
        'Clothing': ['T-Shirt', 'Jeans', 'Jacket', 'Sneakers'],
        'Home & Kitchen': ['Blender', 'Coffee Maker', 'Toaster', 'Air Fryer'],
        'Books': ['Fiction', 'Non-Fiction', 'Sci-Fi', 'Biography'],
        'Sports': ['Basketball', 'Yoga Mat', 'Dumbbells', 'Running Shoes']
    }
    
    data = []
    for date in dates:
        category = np.random.choice(categories)
        product = np.random.choice(products[category])
        quantity = np.random.randint(1, 10)
        unit_price = np.round(np.random.uniform(10, 500), 2)
        total_price = np.round(quantity * unit_price, 2)
        
        # Add some missing values for "Cleaning" demonstration
        if np.random.random() < 0.05:
            quantity = np.nan
        
        data.append([date, category, product, quantity, unit_price, total_price])
        
    df = pd.DataFrame(data, columns=['Date', 'Category', 'Product', 'Quantity', 'UnitPrice', 'TotalPrice'])
    df.to_csv(filename, index=False)
    print(f"Sample data generated: {filename}")

if __name__ == "__main__":
    import os
    if not os.path.exists('data'):
        os.makedirs('data')
    generate_sample_data()
