"""
Test suite for data cleaning module
"""

import pytest
import pandas as pd
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.data_cleaner import (
    load_data,
    check_missing_values,
    check_duplicates,
    remove_duplicates,
    fill_missing_ages,
    validate_emails,
    standardize_phone
)


class TestDataCleaner:
    """Tests for data cleaning functions."""
    
    def test_load_data(self):
        """Test loading CSV data."""
        df = load_data('data/raw/student_data.csv')
        assert isinstance(df, pd.DataFrame)
        assert len(df) > 0
    
    def test_check_missing_values(self):
        """Test missing values detection."""
        df = pd.DataFrame({
            'name': ['Huda', None, 'Jhanzaib'],
            'age': [20, 19, None]
        })
        missing = check_missing_values(df)
        assert missing['name'] == 1
        assert missing['age'] == 1
    
    def test_check_duplicates(self):
        """Test duplicate detection."""
        df = pd.DataFrame({
            'name': ['Huda', 'Huda', 'Jhanzaib'],
            'age': [20, 20, 21]
        })
        assert check_duplicates(df) == 1
    
    def test_remove_duplicates(self):
        """Test removing duplicates."""
        df = pd.DataFrame({
            'name': ['Huda', 'Huda', 'Jhanzaib'],
            'age': [20, 20, 21]
        })
        cleaned = remove_duplicates(df)
        assert len(cleaned) == 2
    
    def test_fill_missing_ages(self):
        """Test filling missing ages with median."""
        df = pd.DataFrame({
            'name': ['Huda', 'Haram', 'Jhanzaib'],
            'age': [20, None, 21]
        })
        filled = fill_missing_ages(df)
        assert filled['age'].isnull().sum() == 0
        assert filled.loc[1, 'age'] == 20.5  # median of [20, 21]
    
    def test_validate_emails(self):
        """Test email validation."""
        df = pd.DataFrame({
            'name': ['Huda', 'Jhanzaib'],
            'email': ['huda@email.com', 'invalid-email']
        })
        valid = validate_emails(df)
        assert len(valid) == 1
        assert 'huda@email.com' in valid['email'].values
    
    def test_standardize_phone(self):
        """Test phone standardization."""
        df = pd.DataFrame({
            'name': ['Huda', 'Haram'],
            'phone': ['03001234567', None]
        })
        standardized = standardize_phone(df)
        assert standardized.loc[1, 'phone'] == 'Unknown'
