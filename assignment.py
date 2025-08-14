import pandas as pd

def clean_dataset(df):
  """
  Cleans and preprocesses a messy dataset.

  This function applies a series of data cleaning steps:
  1. Handling missing values
  2. Correcting data types
  3. Standardizing string formats
  4. Removing duplicates
  5. Converting date columns

  Args:
    df: A pandas DataFrame with messy data.

  Returns:
    A cleaned and preprocessed pandas DataFrame.
  """
  # Task 1: Handle missing age values
  # Hint: Fill missing age values with the mean age
  # Your code here

  # Task 2: Convert salary to numeric
  # Hint: Remove non-numeric characters and convert to float
  # Your code here

  # Task 3: Standardize city names
  # Hint: Convert to lowercase and strip whitespace
  # Your code here

  # Task 4: Remove duplicate rows
  # Hint: Use drop_duplicates()
  # Your code here

  # Task 5: Convert join_date to datetime
  # Hint: Use pd.to_datetime()
  # Your code here

  return df
