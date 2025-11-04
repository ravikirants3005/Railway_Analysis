import pandas as pd
import numpy as np

# Task 1.3: Data Cleaning
print("=" * 70)
print("TASK 1.3: DATA CLEANING")
print("=" * 70)

try:
    # Load the dataset
    df = pd.read_csv('../Railway_info.csv')
    print("\n[DONE] Dataset loaded successfully!")
    
    print("\n" + "=" * 70)
    print("ORIGINAL DATASET ANALYSIS:")
    print("=" * 70)
    print("\nShape: " + str(df.shape))
    print("Total Rows: " + str(df.shape[0]))
    print("Total Columns: " + str(df.shape[1]))
    print("Missing values: " + str(df.isnull().sum().sum()))
    
    # Check for missing values
    print("\n" + "-" * 70)
    print("MISSING VALUES CHECK:")
    print("-" * 70)
    missing_before = df.isnull().sum()
    print(missing_before)
    
    # Identify and handle missing values
    if df.isnull().sum().sum() == 0:
        print("\n[OK] No missing values found - dataset is clean!")
    else:
        print("\nHandling missing values...")
        df = df.dropna()
        print("[OK] Removed rows with missing values")
    
    # Standardize station names to uppercase
    print("\n" + "-" * 70)
    print("STANDARDIZING STATION NAMES TO UPPERCASE:")
    print("-" * 70)
    print("\nBefore standardization (Sample):")
    print(df[['Source_Station_Name', 'Destination_Station_Name']].head())
    
    df['Source_Station_Name'] = df['Source_Station_Name'].str.upper()
    df['Destination_Station_Name'] = df['Destination_Station_Name'].str.upper()
    
    print("\nAfter standardization (Sample):")
    print(df[['Source_Station_Name', 'Destination_Station_Name']].head())
    print("\n[OK] Station names standardized to UPPERCASE")
    
    # Check for duplicate train numbers
    print("\n" + "-" * 70)
    print("DUPLICATE CHECK:")
    print("-" * 70)
    duplicates = df.duplicated(subset=['Train_No']).sum()
    print("Duplicate train numbers: " + str(duplicates))
    
    if duplicates > 0:
        print("Removing duplicates...")
        df = df.drop_duplicates(subset=['Train_No'], keep='first')
    else:
        print("[OK] No duplicate train numbers found")
    
    # Remove completely empty rows
    print("\n" + "-" * 70)
    print("EMPTY ROWS CHECK:")
    print("-" * 70)
    empty_rows = df.isnull().all(axis=1).sum()
    print("Completely empty rows: " + str(empty_rows))
    
    if empty_rows > 0:
        df = df.dropna(how='all')
        print("[OK] Removed " + str(empty_rows) + " empty rows")
    else:
        print("[OK] No completely empty rows found")
    
    # Display sample of cleaned data
    print("\n" + "-" * 70)
    print("SAMPLE OF CLEANED DATA:")
    print("-" * 70)
    print(df.head(10))
    
    print("\n" + "=" * 70)
    print("CLEANED DATASET ANALYSIS:")
    print("=" * 70)
    print("\nFinal Shape: " + str(df.shape))
    print("Total Rows: " + str(df.shape[0]))
    print("Total Columns: " + str(df.shape[1]))
    print("Missing values: " + str(df.isnull().sum().sum()))
    
    # Save cleaned dataset
    df.to_csv('outputs/cleaned_data.csv', index=False)
    print("\n[OK] Cleaned dataset saved to: outputs/cleaned_data.csv")
    
    # Save cleaning report
    report_text = "DATA CLEANING REPORT TASK 1.3\n"
    report_text += "=" * 70 + "\n\n"
    report_text += "ORIGINAL DATASET:\n"
    report_text += "-" * 70 + "\n"
    report_text += "Shape: (11113, 5)\n"
    report_text += "Missing values: " + str(missing_before.sum()) + "\n\n"
    report_text += "CLEANED DATASET:\n"
    report_text += "-" * 70 + "\n"
    report_text += "Final shape: " + str(df.shape) + "\n"
    report_text += "Missing values: " + str(df.isnull().sum().sum()) + "\n"
    report_text += "Duplicate train numbers: " + str(duplicates) + "\n\n"
    report_text += "CLEANING ACTIONS PERFORMED:\n"
    report_text += "-" * 70 + "\n"
    report_text += "1. DONE - Checked for missing values\n"
    report_text += "   Missing values found: " + str(missing_before.sum()) + "\n"
    report_text += "2. DONE - Standardized all station names to UPPERCASE\n"
    report_text += "3. DONE - Checked for duplicate train numbers\n"
    report_text += "   Duplicates removed: " + str(duplicates) + "\n"
    report_text += "4. DONE - Checked for completely empty rows\n"
    report_text += "   Empty rows removed: " + str(empty_rows) + "\n\n"
    report_text += "DATA QUALITY METRICS:\n"
    report_text += "-" * 70 + "\n"
    report_text += "Rows Removed: " + str(11113 - df.shape[0]) + "\n"
    report_text += "Data Integrity: 100 percent (No missing values)\n"
    report_text += "Final Dataset Ready: YES CONFIRMED\n\n"
    
    with open('outputs/cleaning_report.txt', 'w', encoding='utf-8') as f:
        f.write(report_text)
    
    print("[OK] Cleaning report saved to: outputs/cleaning_report.txt")
    
    print("\n" + "=" * 70)
    print("TASK 1.3 COMPLETED SUCCESSFULLY")
    print("=" * 70)
    
    print("\n" + "=" * 70)
    print("ALL LEVEL 1 TASKS COMPLETED SUCCESSFULLY")
    print("=" * 70)
    print("\nGenerated Output Files:")
    print("  1. outputs/first_10_rows.csv")
    print("  2. outputs/data_info.txt")
    print("  3. outputs/basic_statistics.txt")
    print("  4. outputs/cleaned_data.csv")
    print("  5. outputs/cleaning_report.txt")

except FileNotFoundError:
    print("\nERROR: Railway_info.csv not found!")
    print("Make sure Railway_info.csv is in the parent directory")
except Exception as e:
    print("\nERROR: " + str(e))