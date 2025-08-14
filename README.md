# Data Cleaning and Preprocessing with Pandas Assignment

## Problem Description

In this assignment, you will work on a real-world data cleaning and preprocessing task using the pandas library. You will be given a messy dataset with various issues, such as missing values, incorrect data types, and inconsistent formatting. Your goal is to clean the dataset and prepare it for analysis.

## Learning Objectives

By completing this assignment, you will learn:
- How to identify and handle missing data in a DataFrame
- How to correct data types of columns
- How to standardize string formatting
- How to remove duplicate records
- How to apply functions to clean and transform data

## Setup Instructions

1.  Install the required dependencies:
    ```bash
    pip install -r requirements.txt
    ```

2.  Make sure you have the following packages installed:
    -   pandas (>=1.3.0)

## Instructions

1.  Open the `assignment.py` file.
2.  You will find a function definition: `clean_dataset(df)`.
3.  The function takes a pandas DataFrame as input.
4.  Your tasks are to:
    *   **Task 1**: Handle missing values in the `age` column by filling them with the mean age.
    *   **Task 2**: Convert the `salary` column to a numeric type, removing any non-numeric characters.
    *   **Task 3**: Standardize the `city` column by converting all city names to lowercase and removing leading/trailing whitespace.
    *   **Task 4**: Remove any duplicate rows from the dataset.
    *   **Task 5**: Convert the `join_date` column to a datetime object.

## Hints

*   Use `df['age'].fillna(df['age'].mean(), inplace=True)` for Task 1.
*   For Task 2, use `.str.replace()` to remove characters like '$' and ',' before converting with `pd.to_numeric()`.
*   For Task 3, use `.str.lower()` and `.str.strip()`.
*   Use `df.drop_duplicates(inplace=True)` for Task 4.
*   Use `pd.to_datetime()` for Task 5.

## Testing Your Solution

Run the test file to verify your implementation:

```bash
python test.py
```

The tests will check:

-   That the returned DataFrame has the expected shape and data types
-   That missing values have been handled correctly
-   That string formatting has been standardized
-   That duplicate rows have been removed

## Expected Output

The function should return a cleaned pandas DataFrame with all the specified transformations applied.

## Sample Data Format

The input DataFrame will have the following columns and potential issues:

-   `name` (string)
-   `age` (float, with missing values)
-   `city` (string, with inconsistent capitalization and whitespace)
-   `salary` (string, with '$' and ',' characters)
-   `join_date` (string, in 'YYYY-MM-DD' format)

## Troubleshooting

### Common Errors

-   `ValueError: could not convert string to float`: This likely means you haven't cleaned the `salary` column properly before trying to convert it to a numeric type.
-   `AttributeError: 'Series' object has no attribute 'str'`: Make sure the column you are trying to apply string operations to is of a string/object dtype.

## Further Exploration (Optional)

*   Explore more advanced data cleaning techniques, such as using regular expressions for more complex string manipulations.
*   How would you handle outliers in the `salary` column?
*   Can you create a new feature, such as the day of the week the employee joined?
*   Look into using data cleaning libraries like `datacleaner` or `pyjanitor`.

## Resources

-   [A Comprehensive Guide to Data Cleaning](https://www.tableau.com/learn/articles/what-is-data-cleaning)
-   [Data Cleaning with Python and Pandas: A Tutorial](https://www.datacamp.com/community/tutorials/data-cleaning-python)
-   [Pandas Documentation on Data Cleaning](https://pandas.pydata.org/docs/user_guide/missing_data.html)
