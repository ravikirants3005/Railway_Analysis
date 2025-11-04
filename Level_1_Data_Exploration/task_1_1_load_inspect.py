import pandas as pd
import os

# Task 1.1: Load and Inspect Data
print("=" * 70)
print("TASK 1.1: LOAD AND INSPECT DATA")
print("=" * 70)

try:
    # Load the dataset
    df = pd.read_csv('../Railway_info.csv')
    print("\n✓ Dataset loaded successfully!")
    
    # Display first 10 rows
    print("\n" + "=" * 70)
    print("FIRST 10 ROWS OF THE DATASET:")
    print("=" * 70)
    print(df.head(10))
    
    # Save first 10 rows to output
    df.head(10).to_csv('outputs/first_10_rows.csv', index=False)
    print("\n✓ First 10 rows saved to: outputs/first_10_rows.csv")
    
    # Display basic structure information
    print("\n" + "=" * 70)
    print("DATASET STRUCTURE INFORMATION:")
    print("=" * 70)
    
    print(f"\nDataset Shape: {df.shape}")
    print(f"Total Rows: {df.shape[0]}")
    print(f"Total Columns: {df.shape[1]}")
    
    print("\n" + "-" * 70)
    print("COLUMN NAMES AND DATA TYPES:")
    print("-" * 70)
    print(df.dtypes)
    
    print("\n" + "-" * 70)
    print("MISSING VALUES CHECK:")
    print("-" * 70)
    missing = df.isnull().sum()
    print(missing)
    print(f"\nTotal Missing Values: {missing.sum()}")
    
    print("\n" + "-" * 70)
    print("DATASET INFO:")
    print("-" * 70)
    df.info()
    
    # Create comprehensive data info file
    with open('outputs/data_info.txt', 'w') as f:
        f.write("=" * 70 + "\n")
        f.write("DATA EXPLORATION REPORT - TASK 1.1\n")
        f.write("=" * 70 + "\n\n")
        
        f.write("DATASET OVERVIEW:\n")
        f.write("-" * 70 + "\n")
        f.write(f"Dataset Shape: {df.shape}\n")
        f.write(f"Total Rows: {df.shape[0]}\n")
        f.write(f"Total Columns: {df.shape[1]}\n")
        
        f.write("\n\nCOLUMN INFORMATION:\n")
        f.write("-" * 70 + "\n")
        f.write(str(df.dtypes))
        
        f.write("\n\n\nMISSING VALUES ANALYSIS:\n")
        f.write("-" * 70 + "\n")
        f.write(str(missing))
        f.write(f"\n\nTotal Missing Values: {missing.sum()}\n")
        
        f.write("\n\nDESCRIPTIVE STATISTICS:\n")
        f.write("-" * 70 + "\n")
        f.write(str(df.describe()))
        
        f.write("\n\n\nFIRST 10 ROWS:\n")
        f.write("-" * 70 + "\n")
        f.write(df.head(10).to_string())
        
        f.write("\n\n\nLAST 10 ROWS:\n")
        f.write("-" * 70 + "\n")
        f.write(df.tail(10).to_string())
        
        f.write("\n\n\nUNIQUE VALUES COUNT:\n")
        f.write("-" * 70 + "\n")
        for col in df.columns:
            f.write(f"{col}: {df[col].nunique()} unique values\n")
    
    print("\n✓ Data info report saved to: outputs/data_info.txt")
    
    print("\n" + "=" * 70)
    print("✓✓✓ TASK 1.1 COMPLETED SUCCESSFULLY! ✓✓✓")
    print("=" * 70)

except FileNotFoundError:
    print("\n❌ ERROR: Railway_info.csv not found!")
    print("Make sure Railway_info.csv is in the parent directory")
except Exception as e:
    print(f"\n❌ ERROR: {str(e)}")
