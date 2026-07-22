# Data Cleaning Report

## Dataset Overview
- **Source:** Sample student dataset
- **Original Records:** 20 rows
- **Final Records:** 15 rows
- **Columns:** id, name, age, grade, email, phone, enrollment_date

## Issues Found

### 1. Duplicate Records
- **Count:** 5 duplicate rows found
- **Action:** Removed all duplicates
- **Impact:** Reduced dataset from 20 to 15 unique records

### 2. Missing Values
| Column | Missing Count | Action Taken |
|--------|--------------|--------------|
| age | 1 | Filled with median (19.5) |
| enrollment_date | 1 | Filled with mode (2025-01-15) |
| phone | 1 | Filled with "Unknown" |
| name | 1 | Row removed |

### 3. Invalid Email
- **Count:** 1 invalid email
- **Action:** Removed row with invalid email format

### 4. Data Type Issues
- **enrollment_date:** Some invalid date formats
- **Action:** Standardized to YYYY-MM-DD format

## Cleaning Steps

1. **Loaded** raw dataset
2. **Removed** 5 duplicate rows
3. **Filled** missing ages with median
4. **Filled** missing dates with mode
5. **Validated** email formats
6. **Standardized** phone numbers
7. **Removed** rows with missing names

## Before vs After

| Metric | Before | After |
|--------|--------|-------|
| Total Rows | 20 | 15 |
| Duplicates | 5 | 0 |
| Missing Values | 4 | 0 |

## Recommendations

1. Implement **data validation** at entry point
2. Use **drop-down menus** for grade selection
3. Add **email format validation** in forms
4. Make **name field mandatory**
5. Use **date pickers** for enrollment dates

## Tools Used

- Python 3.8
- Pandas
- NumPy
- Jupyter Notebook

---

*Report generated for AI Internship Day 2 Challenge*
