# DataLens – Data Analysis and Visualization Tool

DataLens is a Python-based data analysis tool designed to process structured datasets, perform exploratory data analysis (EDA), and generate meaningful visualizations. This project demonstrates the usage of the Python data science stack (NumPy, Pandas, Matplotlib) for real-world data tasks.

## 🚀 Features

- **Data Cleaning**: Automates the process of handling missing values and correcting data types.
- **Data Manipulation**: Uses Pandas for efficient grouping, aggregation, and transformation of large datasets.
- **Statistical Analysis**: Leverages NumPy for numerical operations and statistical summaries.
- **Visual Insights**: Generates high-quality charts using Matplotlib to identify trends and patterns.

## 📁 Project Structure

```text
DataLens/
├── data/               # Contains raw and processed datasets (CSV)
├── scripts/            # Helper scripts (e.g., data generation)
├── output/             # Generated visualizations and reports
├── main.py             # Principal analysis script
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
```

## 🛠️ Setup & Installation

1. **Clone the repository**:

   ```bash
   git clone https://github.com/aravind-setty/DataLens.git
   cd DataLens
   ```

2. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

3. **Generate Sample Data** (Optional):

   ```bash
   python scripts/generate_data.py
   ```

4. **Run Analysis**:
   ```bash
   python main.py
   ```

## 📊 Visualizations Generated

After running the tool, the following visualizations are available in the `output/` directory:

- `sales_by_category.png`: Bar chart showing total revenue per product category.
- `monthly_sales_trend.png`: Line chart tracking sales trends over time.
- `top_products.png`: Horizontal bar chart of the top 10 best-selling products.

## 📝 Analysis Workflow

1. **Data Ingestion**: Reading CSV data using `pd.read_csv()`.
2. **Preprocessing**: Handling null values in 'Quantity' and normalizing date formats.
3. **Aggregation**: Calculating total revenue per category and time period.
4. **Visualization**: Plotting results to gain business intelligence insights.

## 🛠️ Tech Stack

- **Language**: Python
- **Libraries**: NumPy, Pandas, Matplotlib
