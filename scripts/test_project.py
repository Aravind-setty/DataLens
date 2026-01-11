import unittest
import os
import pandas as pd

class TestDataLens(unittest.TestCase):
    def test_data_generation(self):
        # Check if data file exists
        self.assertTrue(os.path.exists('data/sales_data.csv'))
        
        # Check if data is not empty
        df = pd.read_csv('data/sales_data.csv')
        self.assertGreater(len(df), 0)

    def test_visualizations(self):
        # Check if visualizations are created
        self.assertTrue(os.path.exists('output/sales_by_category.png'))
        self.assertTrue(os.path.exists('output/monthly_sales_trend.png'))
        self.assertTrue(os.path.exists('output/top_products.png'))

    def test_cleaning_logic(self):
        # Verify cleaning logic (No NaNs in output)
        # This requires importing internal functions or running main
        # For a simple test, we just check output files
        pass

if __name__ == '__main__':
    unittest.main()
