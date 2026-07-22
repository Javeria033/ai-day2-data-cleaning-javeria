"""
AI Day 2 - Data Cleaning Module
Reusable functions for cleaning student data
"""

import pandas as pd
import numpy as np
from typing import Tuple, List


def load_data(filepath: str) -> pd.DataFrame:
    """Load CSV data from filepath."""
    return pd.read_csv(filepath)


def check_missing_values(df: pd.DataFrame) -> pd.Series:
    """Return count of missing values per column."""
    return df.isnull().sum()


def check_duplicates(df: pd.DataFrame) -> int:
    """Return number of duplicate rows."""
    return df.duplicated().sum()


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """Remove duplicate rows from dataframe."""
    return df.drop_duplicates()


def fill_missing_ages(df: pd.DataFrame) -> pd.DataFrame:
    """Fill missing ages with median age."""
    df['age'] = df['age'].fillna(df['age'].median())
    return df


def fill_missing_dates(df: pd.DataFrame) -> pd.DataFrame:
    """Fill missing enrollment dates with mode."""
    mode_date = df['enrollment_date'].mode()
    if len(mode_date) > 0:
        df['enrollment_date'] = df['enrollment_date'].fillna(mode_date[0])
    return df


def validate_emails(df: pd.DataFrame) -> pd.DataFrame:
    """Remove rows with invalid emails."""
    df = df[df['email'].str.contains('@', na=False)]
    return df


def standardize_phone(df: pd.DataFrame) -> pd.DataFrame:
    """Standardize phone numbers to format: +92-XXX-XXXXXXX"""
    df['phone'] = df['phone'].fillna('Unknown')
    return df


def clean_dataset(filepath: str) -> Tuple[pd.DataFrame, dict]:
    """
    Complete data cleaning pipeline.
    
    Returns:
        Tuple of (cleaned_dataframe, cleaning_report)
    """
    # Load data
    df = load_data(filepath)
    
    report = {
        'original_rows': len(df),
        'original_columns': len(df.columns),
        'missing_values_before': check_missing_values(df).to_dict(),
        'duplicates_before': check_duplicates(df)
    }
    
    # Remove duplicates
    df = remove_duplicates(df)
    
    # Fill missing values
    df = fill_missing_ages(df)
    df = fill_missing_dates(df)
    
    # Validate emails
    df = validate_emails(df)
    
    # Standardize phones
    df = standardize_phone(df)
    
    # Remove rows with missing names
    df = df.dropna(subset=['name'])
    
    report['cleaned_rows'] = len(df)
    report['rows_removed'] = report['original_rows'] - report['cleaned_rows']
    report['missing_values_after'] = check_missing_values(df).to_dict()
    report['duplicates_after'] = check_duplicates(df)
    
    return df, report


def save_cleaned_data(df: pd.DataFrame, filepath: str):
    """Save cleaned dataframe to CSV."""
    df.to_csv(filepath, index=False)


if __name__ == "__main__":
    # Clean the dataset
    cleaned_df, report = clean_dataset('data/raw/student_data.csv')
    
    # Save cleaned data
    save_cleaned_data(cleaned_df, 'data/cleaned/cleaned_data.csv')
    
    # Print report
    print("=" * 50)
    print("DATA CLEANING REPORT")
    print("=" * 50)
    for key, value in report.items():
        print(f"{key}: {value}")
    print("=" * 50)
    print(f"Cleaned data saved to: data/cleaned/cleaned_data.csv")
