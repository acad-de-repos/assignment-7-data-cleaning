import unittest
import pandas as pd
import numpy as np
from assignment import clean_dataset

class TestDataCleaning(unittest.TestCase):
    def setUp(self):
        """Set up a messy DataFrame for testing"""
        data = {
            'name': ['Alice', 'Bob', 'Charlie', 'Alice', 'David'],
            'age': [30, np.nan, 35, 30, 40],
            'city': [' New York ', 'Los Angeles', 'chicago', ' New York ', 'houston'],
            'salary': ['$50,000', '$60,000', '$70,000', '$50,000', '$80,000'],
            'join_date': ['2022-01-15', '2021-11-20', '2023-03-10', '2022-01-15', '2020-05-01']
        }
        self.df = pd.DataFrame(data)

    def test_clean_dataset(self):
        """Test the overall data cleaning process"""
        cleaned_df = clean_dataset(self.df.copy())

        # Test missing value handling
        self.assertFalse(cleaned_df['age'].isnull().any())

        # Test data type conversion
        self.assertTrue(pd.api.types.is_numeric_dtype(cleaned_df['salary']))
        self.assertTrue(pd.api.types.is_datetime64_any_dtype(cleaned_df['join_date']))

        # Test string standardization
        self.assertEqual(cleaned_df['city'].iloc[0], 'new york')

        # Test duplicate removal
        self.assertEqual(cleaned_df.shape[0], 4)

if __name__ == '__main__':
    unittest.main()
