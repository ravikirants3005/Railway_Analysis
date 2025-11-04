import pandas as pd

# Task 2.2: Grouping and Aggregation
print("=" * 70)
print("TASK 2.2: GROUPING AND AGGREGATION")
print("=" * 70)

try:
    # Load the dataset
    df = pd.read_csv('../Railway_info.csv')
    
    # Standardize station names
    df['Source_Station_Name'] = df['Source_Station_Name'].str.upper()
    df['Destination_Station_Name'] = df['Destination_Station_Name'].str.upper()
    
    print("\n[DONE] Dataset loaded successfully!")
    
    # ========== AGGREGATION 1: GROUP BY SOURCE STATION ==========
    print("\n" + "=" * 70)
    print("AGGREGATION 1: TRAINS PER SOURCE STATION")
    print("=" * 70)
    
    source_counts = df.groupby('Source_Station_Name')['Train_No'].count().sort_values(ascending=False)
    
    print("\nTop 20 source stations by train count:")
    print(source_counts.head(20))
    
    # Save source station summary
    source_counts.to_csv('outputs/trains_per_source_station.csv', header=['Train_Count'])
    print("\n[OK] Source station summary saved to: outputs/trains_per_source_station.csv")
    
    # ========== AGGREGATION 2: GROUP BY DESTINATION STATION ==========
    print("\n" + "=" * 70)
    print("AGGREGATION 2: TRAINS PER DESTINATION STATION")
    print("=" * 70)
    
    dest_counts = df.groupby('Destination_Station_Name')['Train_No'].count().sort_values(ascending=False)
    
    print("\nTop 20 destination stations by train count:")
    print(dest_counts.head(20))
    
    # Save destination station summary
    dest_counts.to_csv('outputs/trains_per_destination_station.csv', header=['Train_Count'])
    print("\n[OK] Destination station summary saved to: outputs/trains_per_destination_station.csv")
    
    # ========== AGGREGATION 3: GROUP BY DAY OF WEEK ==========
    print("\n" + "=" * 70)
    print("AGGREGATION 3: TRAINS BY DAY OF WEEK")
    print("=" * 70)
    
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    day_counts = df.groupby('days')['Train_No'].count()
    day_counts = day_counts.reindex(day_order, fill_value=0)
    
    print("\nTrains by day of week:")
    print(day_counts)
    
    # Save day summary
    day_counts.to_csv('outputs/trains_per_day.csv', header=['Train_Count'])
    print("\n[OK] Day summary saved to: outputs/trains_per_day.csv")
    
    # ========== AGGREGATION 4: CALCULATE AVERAGES ==========
    print("\n" + "=" * 70)
    print("AGGREGATION 4: AVERAGE CALCULATIONS")
    print("=" * 70)
    
    avg_trains_per_source = len(df) / len(source_counts)
    avg_trains_per_destination = len(df) / len(dest_counts)
    avg_trains_per_day = len(df) / 7
    
    print("\nAverage trains per source station: " + str(round(avg_trains_per_source, 2)))
    print("Average trains per destination station: " + str(round(avg_trains_per_destination, 2)))
    print("Average trains per day: " + str(round(avg_trains_per_day, 2)))
    
    # ========== AGGREGATION 5: BUSIEST ROUTE PAIRS ==========
    print("\n" + "=" * 70)
    print("AGGREGATION 5: TOP 15 BUSIEST ROUTE PAIRS")
    print("=" * 70)
    
    df['Route'] = df['Source_Station_Name'] + ' TO ' + df['Destination_Station_Name']
    route_counts = df.groupby('Route')['Train_No'].count().sort_values(ascending=False).head(15)
    
    print("\nTop 15 busiest routes:")
    print(route_counts)
    
    route_counts.to_csv('outputs/busiest_routes.csv', header=['Train_Count'])
    print("\n[OK] Busiest routes saved to: outputs/busiest_routes.csv")
    
    # ========== COMPREHENSIVE AGGREGATION REPORT ==========
    print("\n" + "=" * 70)
    print("GENERATING AGGREGATION REPORT")
    print("=" * 70)
    
    report_text = "GROUPING AND AGGREGATION REPORT TASK 2.2\n"
    report_text += "=" * 70 + "\n\n"
    report_text += "AGGREGATION RESULTS:\n"
    report_text += "-" * 70 + "\n\n"
    report_text += "1. UNIQUE STATIONS:\n"
    report_text += "   Source stations: " + str(len(source_counts)) + "\n"
    report_text += "   Destination stations: " + str(len(dest_counts)) + "\n\n"
    report_text += "2. AVERAGE STATISTICS:\n"
    report_text += "   Avg trains per source: " + str(round(avg_trains_per_source, 2)) + "\n"
    report_text += "   Avg trains per destination: " + str(round(avg_trains_per_destination, 2)) + "\n"
    report_text += "   Avg trains per day: " + str(round(avg_trains_per_day, 2)) + "\n\n"
    report_text += "3. TOP 5 SOURCE STATIONS:\n"
    for i, (station, count) in enumerate(source_counts.head(5).items(), 1):
        report_text += "   " + str(i) + ". " + station + ": " + str(count) + " trains\n"
    report_text += "\n"
    report_text += "4. TOP 5 DESTINATION STATIONS:\n"
    for i, (station, count) in enumerate(dest_counts.head(5).items(), 1):
        report_text += "   " + str(i) + ". " + station + ": " + str(count) + " trains\n"
    report_text += "\n"
    report_text += "5. DAILY DISTRIBUTION:\n"
    for day, count in day_counts.items():
        report_text += "   " + day + ": " + str(count) + " trains\n"
    report_text += "\n"
    report_text += "6. TOP 5 BUSIEST ROUTES:\n"
    for i, (route, count) in enumerate(route_counts.head(5).items(), 1):
        report_text += "   " + str(i) + ". " + route + ": " + str(count) + " trains\n"
    report_text += "\n"
    report_text += "FILES GENERATED:\n"
    report_text += "-" * 70 + "\n"
    report_text += "- outputs/trains_per_source_station.csv\n"
    report_text += "- outputs/trains_per_destination_station.csv\n"
    report_text += "- outputs/trains_per_day.csv\n"
    report_text += "- outputs/busiest_routes.csv\n"
    report_text += "- outputs/aggregation_report.txt\n"
    
    with open('outputs/aggregation_report.txt', 'w', encoding='utf-8') as f:
        f.write(report_text)
    
    print("\n[OK] Aggregation report saved to: outputs/aggregation_report.txt")
    
    print("\n" + "=" * 70)
    print("TASK 2.2 COMPLETED SUCCESSFULLY")
    print("=" * 70)

except FileNotFoundError:
    print("\nERROR: Railway_info.csv not found!")
except Exception as e:
    print("\nERROR: " + str(e))
