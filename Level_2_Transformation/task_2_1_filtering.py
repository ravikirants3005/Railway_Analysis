import pandas as pd

# Task 2.1: Data Filtering
print("=" * 70)
print("TASK 2.1: DATA FILTERING")
print("=" * 70)

try:
    # Load the cleaned dataset
    df = pd.read_csv('../Railway_info.csv')
    
    # Standardize station names to uppercase (same as cleaning)
    df['Source_Station_Name'] = df['Source_Station_Name'].str.upper()
    df['Destination_Station_Name'] = df['Destination_Station_Name'].str.upper()
    
    print("\n[DONE] Dataset loaded successfully!")
    print("Total trains in dataset: " + str(len(df)))
    
    # ========== FILTER 1: TRAINS OPERATING ON SATURDAYS ==========
    print("\n" + "=" * 70)
    print("FILTER 1: TRAINS OPERATING ON SATURDAY")
    print("=" * 70)
    
    saturday_trains = df[df['days'] == 'Saturday']
    print("\nTrains operating on Saturday: " + str(len(saturday_trains)))
    print("\nSample of Saturday trains (First 10):")
    print(saturday_trains.head(10))
    
    # Save Saturday trains
    saturday_trains.to_csv('outputs/saturday_trains.csv', index=False)
    print("\n[OK] Saturday trains saved to: outputs/saturday_trains.csv")
    
    # ========== FILTER 2: TRAINS FROM SPECIFIC STATION ==========
    print("\n" + "=" * 70)
    print("FILTER 2: TRAINS FROM SPECIFIC STATION")
    print("=" * 70)
    
    # Selected station: MADGOAN JN.
    selected_station = 'MADGOAN JN.'
    
    station_trains = df[df['Source_Station_Name'] == selected_station]
    print("\nTrains starting from " + selected_station + ": " + str(len(station_trains)))
    print("\nSample trains from " + selected_station + ":")
    print(station_trains.head(10))
    
    # Save station-specific trains
    station_trains.to_csv('outputs/trains_from_selected_station.csv', index=False)
    print("\n[OK] Trains from " + selected_station + " saved to: outputs/trains_from_selected_station.csv")
    
    # ========== FILTER 3: TRAINS GOING TO SPECIFIC DESTINATION ==========
    print("\n" + "=" * 70)
    print("FILTER 3: TRAINS GOING TO SPECIFIC DESTINATION")
    print("=" * 70)
    
    # Selected destination: CST-MUMBAI
    selected_destination = 'CST-MUMBAI'
    
    dest_trains = df[df['Destination_Station_Name'] == selected_destination]
    print("\nTrains going to " + selected_destination + ": " + str(len(dest_trains)))
    print("\nSample trains going to " + selected_destination + ":")
    print(dest_trains.head(10))
    
    # Save destination-specific trains
    dest_trains.to_csv('outputs/trains_to_destination.csv', index=False)
    print("\n[OK] Trains to " + selected_destination + " saved to: outputs/trains_to_destination.csv")
    
    # ========== FILTER 4: MULTIPLE DAY FILTER ==========
    print("\n" + "=" * 70)
    print("FILTER 4: TRAINS OPERATING ON WEEKDAYS (MON-FRI)")
    print("=" * 70)
    
    weekdays = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
    weekday_trains = df[df['days'].isin(weekdays)]
    print("\nTrains operating on weekdays: " + str(len(weekday_trains)))
    print("Percentage of total: " + str(round((len(weekday_trains) / len(df)) * 100, 2)) + "%")
    
    weekday_trains.to_csv('outputs/weekday_trains.csv', index=False)
    print("\n[OK] Weekday trains saved to: outputs/weekday_trains.csv")
    
    # ========== SUMMARY REPORT ==========
    print("\n" + "=" * 70)
    print("FILTERING SUMMARY")
    print("=" * 70)
    
    summary_text = "DATA FILTERING REPORT TASK 2.1\n"
    summary_text += "=" * 70 + "\n\n"
    summary_text += "ORIGINAL DATASET:\n"
    summary_text += "-" * 70 + "\n"
    summary_text += "Total trains: " + str(len(df)) + "\n\n"
    summary_text += "FILTER RESULTS:\n"
    summary_text += "-" * 70 + "\n"
    summary_text += "1. Saturday trains: " + str(len(saturday_trains)) + " trains\n"
    summary_text += "   File: outputs/saturday_trains.csv\n\n"
    summary_text += "2. Trains from " + selected_station + ": " + str(len(station_trains)) + " trains\n"
    summary_text += "   File: outputs/trains_from_selected_station.csv\n\n"
    summary_text += "3. Trains to " + selected_destination + ": " + str(len(dest_trains)) + " trains\n"
    summary_text += "   File: outputs/trains_to_destination.csv\n\n"
    summary_text += "4. Weekday trains (Mon-Fri): " + str(len(weekday_trains)) + " trains (" + str(round((len(weekday_trains) / len(df)) * 100, 2)) + "%)\n"
    summary_text += "   File: outputs/weekday_trains.csv\n\n"
    summary_text += "FILTERING COMPLETED SUCCESSFULLY\n"
    
    with open('outputs/filtering_summary.txt', 'w', encoding='utf-8') as f:
        f.write(summary_text)
    
    print("\nFilters Applied:")
    print("  1. Saturday filter: " + str(len(saturday_trains)) + " records")
    print("  2. Source station filter: " + str(len(station_trains)) + " records")
    print("  3. Destination filter: " + str(len(dest_trains)) + " records")
    print("  4. Weekday filter: " + str(len(weekday_trains)) + " records")
    
    print("\n[OK] Filtering summary saved to: outputs/filtering_summary.txt")
    
    print("\n" + "=" * 70)
    print("TASK 2.1 COMPLETED SUCCESSFULLY")
    print("=" * 70)

except FileNotFoundError:
    print("\nERROR: Railway_info.csv not found!")
except Exception as e:
    print("\nERROR: " + str(e))