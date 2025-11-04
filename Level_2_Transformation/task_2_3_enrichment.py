import pandas as pd

# Task 2.3: Data Enrichment
print("=" * 70)
print("TASK 2.3: DATA ENRICHMENT")
print("=" * 70)

try:
    # Load the dataset
    df = pd.read_csv('../Railway_info.csv')
    
    # Standardize station names
    df['Source_Station_Name'] = df['Source_Station_Name'].str.upper()
    df['Destination_Station_Name'] = df['Destination_Station_Name'].str.upper()
    
    print("\n[DONE] Dataset loaded successfully!")
    print("Original dataset shape: " + str(df.shape))
    print("Original columns: " + str(df.columns.tolist()))
    
    # ========== ENRICHMENT 1: DAY CATEGORY ==========
    print("\n" + "=" * 70)
    print("ENRICHMENT 1: ADDING DAY CATEGORY")
    print("=" * 70)
    
    def categorize_day(day):
        if day in ['Saturday', 'Sunday']:
            return 'Weekend'
        else:
            return 'Weekday'
    
    df['Day_Category'] = df['days'].apply(categorize_day)
    print("\n[OK] Day_Category column added")
    print("Sample data with Day_Category:")
    print(df[['days', 'Day_Category']].head(10))
    
    # Verify the new column
    print("\nDay Category Distribution:")
    print(df['Day_Category'].value_counts())
    
    # ========== ENRICHMENT 2: ROUTE IDENTIFIER ==========
    print("\n" + "=" * 70)
    print("ENRICHMENT 2: ADDING ROUTE IDENTIFIER")
    print("=" * 70)
    
    df['Route_ID'] = df['Source_Station_Name'] + ' TO ' + df['Destination_Station_Name']
    print("\n[OK] Route_ID column added")
    print("Sample routes:")
    print(df['Route_ID'].head(10))
    
    # Count unique routes
    unique_routes = df['Route_ID'].nunique()
    print("\nTotal unique routes: " + str(unique_routes))
    
    # ========== ENRICHMENT 3: ROUTE FREQUENCY RANK ==========
    print("\n" + "=" * 70)
    print("ENRICHMENT 3: ADDING ROUTE FREQUENCY RANK")
    print("=" * 70)
    
    route_frequency = df.groupby('Route_ID').size().reset_index(name='Route_Frequency')
    df = df.merge(route_frequency, on='Route_ID', how='left')
    
    print("\n[OK] Route_Frequency column added")
    print("Sample data with Route_Frequency:")
    print(df[['Route_ID', 'Route_Frequency']].head(10))
    
    # ========== ENRICHMENT 4: TRAFFIC INTENSITY ==========
    print("\n" + "=" * 70)
    print("ENRICHMENT 4: ADDING TRAFFIC INTENSITY CLASSIFICATION")
    print("=" * 70)
    
    def classify_traffic(freq):
        if freq >= 20:
            return 'High'
        elif freq >= 10:
            return 'Medium'
        else:
            return 'Low'
    
    df['Traffic_Intensity'] = df['Route_Frequency'].apply(classify_traffic)
    print("\n[OK] Traffic_Intensity column added")
    print("Traffic Intensity Distribution:")
    print(df['Traffic_Intensity'].value_counts())
    
    # ========== ENRICHMENT 5: STATION TIER ==========
    print("\n" + "=" * 70)
    print("ENRICHMENT 5: ADDING SOURCE STATION TIER")
    print("=" * 70)
    
    station_traffic = df.groupby('Source_Station_Name').size().reset_index(name='Source_Traffic')
    df = df.merge(station_traffic, on='Source_Station_Name', how='left')
    
    def classify_station_tier(traffic):
        if traffic >= 300:
            return 'Tier1_Major'
        elif traffic >= 100:
            return 'Tier2_Important'
        else:
            return 'Tier3_Regular'
    
    df['Source_Station_Tier'] = df['Source_Traffic'].apply(classify_station_tier)
    print("\n[OK] Source_Station_Tier column added")
    print("Station Tier Distribution:")
    print(df['Source_Station_Tier'].value_counts())
    
    # ========== FINAL ENRICHED DATASET ==========
    print("\n" + "=" * 70)
    print("FINAL ENRICHED DATASET SUMMARY")
    print("=" * 70)
    
    print("\nNew dataset shape: " + str(df.shape))
    print("New columns added: " + str(df.shape[1] - 5))
    print("All columns: " + str(df.columns.tolist()))
    
    print("\nSample of enriched data (First 5 rows):")
    print(df[['Train_No', 'days', 'Day_Category', 'Route_ID', 'Route_Frequency', 'Traffic_Intensity', 'Source_Station_Tier']].head())
    
    # Save enriched dataset
    df.to_csv('outputs/enriched_data.csv', index=False)
    print("\n[OK] Enriched dataset saved to: outputs/enriched_data.csv")
    
    # ========== ENRICHMENT REPORT ==========
    print("\n" + "=" * 70)
    print("GENERATING ENRICHMENT REPORT")
    print("=" * 70)
    
    report_text = "DATA ENRICHMENT REPORT TASK 2.3\n"
    report_text += "=" * 70 + "\n\n"
    report_text += "ORIGINAL DATASET:\n"
    report_text += "-" * 70 + "\n"
    report_text += "Shape: (11113, 5)\n"
    report_text += "Columns: Train_No, Train_Name, Source_Station_Name, Destination_Station_Name, days\n\n"
    report_text += "ENRICHED DATASET:\n"
    report_text += "-" * 70 + "\n"
    report_text += "Shape: " + str(df.shape) + "\n"
    report_text += "New Columns Added: 5\n\n"
    report_text += "NEW COLUMNS ADDED:\n"
    report_text += "-" * 70 + "\n"
    report_text += "1. Day_Category: Weekday or Weekend classification\n"
    report_text += "   Values: Weekday, Weekend\n"
    report_text += "   Distribution:\n"
    for cat, count in df['Day_Category'].value_counts().items():
        report_text += "      - " + cat + ": " + str(count) + " records\n"
    report_text += "\n"
    report_text += "2. Route_ID: Source to Destination route identifier\n"
    report_text += "   Total unique routes: " + str(unique_routes) + "\n\n"
    report_text += "3. Route_Frequency: Number of trains per route\n"
    report_text += "   Min: " + str(df['Route_Frequency'].min()) + "\n"
    report_text += "   Max: " + str(df['Route_Frequency'].max()) + "\n"
    report_text += "   Avg: " + str(round(df['Route_Frequency'].mean(), 2)) + "\n\n"
    report_text += "4. Traffic_Intensity: Route traffic classification\n"
    for intensity, count in df['Traffic_Intensity'].value_counts().items():
        report_text += "   - " + intensity + ": " + str(count) + " records\n"
    report_text += "\n"
    report_text += "5. Source_Station_Tier: Station importance classification\n"
    for tier, count in df['Source_Station_Tier'].value_counts().items():
        report_text += "   - " + tier + ": " + str(count) + " records\n"
    report_text += "\n"
    report_text += "ENRICHMENT COMPLETED SUCCESSFULLY\n"
    report_text += "Enhanced dataset ready for advanced analysis\n"
    
    with open('outputs/enrichment_report.txt', 'w', encoding='utf-8') as f:
        f.write(report_text)
    
    print("\n[OK] Enrichment report saved to: outputs/enrichment_report.txt")
    
    print("\n" + "=" * 70)
    print("TASK 2.3 COMPLETED SUCCESSFULLY")
    print("=" * 70)
    print("\nGenerated Files:")
    print("  1. outputs/enriched_data.csv")
    print("  2. outputs/enrichment_report.txt")

except FileNotFoundError:
    print("\nERROR: Railway_info.csv not found!")
except Exception as e:
    print("\nERROR: " + str(e))
