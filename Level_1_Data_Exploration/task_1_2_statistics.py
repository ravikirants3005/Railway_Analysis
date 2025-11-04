import pandas as pd

# Task 1.2: Basic Statistics
print("=" * 70)
print("TASK 1.2: BASIC STATISTICS")
print("=" * 70)

try:
    # Load the dataset
    df = pd.read_csv('../Railway_info.csv')
    print("\n✓ Dataset loaded successfully!")
    
    # Calculate basic statistics
    print("\n" + "=" * 70)
    print("BASIC STATISTICS - DATASET OVERVIEW:")
    print("=" * 70)
    
    # Number of trains
    num_trains = df['Train_No'].nunique()
    print(f"\nTotal number of trains: {num_trains}")
    
    # Unique source stations
    unique_sources = df['Source_Station_Name'].nunique()
    print(f"Unique source stations: {unique_sources}")
    
    # Unique destination stations
    unique_destinations = df['Destination_Station_Name'].nunique()
    print(f"Unique destination stations: {unique_destinations}")
    
    # Total records
    total_records = len(df)
    print(f"Total records in dataset: {total_records}")
    
    # Most common source stations
    print("\n" + "-" * 70)
    print("TOP 10 MOST COMMON SOURCE STATIONS:")
    print("-" * 70)
    source_counts = df['Source_Station_Name'].value_counts().head(10)
    print(source_counts)
    
    # Most common destination stations
    print("\n" + "-" * 70)
    print("TOP 10 MOST COMMON DESTINATION STATIONS:")
    print("-" * 70)
    dest_counts = df['Destination_Station_Name'].value_counts().head(10)
    print(dest_counts)
    
    # Distribution by days
    print("\n" + "-" * 70)
    print("TRAINS BY DAY OF WEEK:")
    print("-" * 70)
    day_counts = df['days'].value_counts()
    print(day_counts)
    
    # Save statistics to file
    stats_summary = f"""{'=' * 70}
BASIC STATISTICS REPORT - TASK 1.2
{'=' * 70}

DATASET OVERVIEW:
{'-' * 70}
Total number of trains: {num_trains}
Unique source stations: {unique_sources}
Unique destination stations: {unique_destinations}
Total records: {total_records}

TOP 10 MOST COMMON SOURCE STATIONS:
{'-' * 70}
{source_counts.to_string()}

TOP 10 MOST COMMON DESTINATION STATIONS:
{'-' * 70}
{dest_counts.to_string()}

TRAINS BY DAY OF WEEK:
{'-' * 70}
{day_counts.to_string()}

ANALYSIS SUMMARY:
{'-' * 70}
- Busiest Source Station: {source_counts.index[0]} ({source_counts.values[0]} trains)
- Busiest Destination Station: {dest_counts.index[0]} ({dest_counts.values[0]} trains)
- Busiest Day: {day_counts.index[0]} ({day_counts.values[0]} trains)
- Least Busy Day: {day_counts.index[-1]} ({day_counts.values[-1]} trains)
"""

    with open('outputs/basic_statistics.txt', 'w') as f:
        f.write(stats_summary)
    
    print("\n✓ Statistics report saved to: outputs/basic_statistics.txt")
    
    print("\n" + "=" * 70)
    print("✓✓✓ TASK 1.2 COMPLETED SUCCESSFULLY! ✓✓✓")
    print("=" * 70)

except FileNotFoundError:
    print("\n❌ ERROR: Railway_info.csv not found!")
except Exception as e:
    print(f"\n❌ ERROR: {str(e)}")
