import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Task 3.1: Pattern Analysis
print("=" * 70)
print("TASK 3.1: PATTERN ANALYSIS")
print("=" * 70)

try:
    # Load the dataset
    df = pd.read_csv('../Railway_info.csv')
    
    # Standardize station names
    df['Source_Station_Name'] = df['Source_Station_Name'].str.upper()
    df['Destination_Station_Name'] = df['Destination_Station_Name'].str.upper()
    
    print("\n[DONE] Dataset loaded successfully!")
    print("Total records: " + str(len(df)))
    
    # ========== PATTERN 1: DISTRIBUTION BY DAY OF WEEK ==========
    print("\n" + "=" * 70)
    print("PATTERN 1: DISTRIBUTION OF TRAINS BY DAY OF WEEK")
    print("=" * 70)
    
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    day_dist = df['days'].value_counts().reindex(day_order)
    
    print("\nTrains by day of week:")
    for day, count in day_dist.items():
        percentage = (count / len(df)) * 100
        print("  " + day + ": " + str(count) + " trains (" + str(round(percentage, 2)) + "%)")
    
    # Create bar plot for day distribution
    plt.figure(figsize=(12, 6))
    day_dist.plot(kind='bar', color='steelblue', edgecolor='black', linewidth=1.2)
    plt.title('Train Distribution by Day of Week', fontsize=16, fontweight='bold')
    plt.xlabel('Day of Week', fontsize=12)
    plt.ylabel('Number of Trains', fontsize=12)
    plt.xticks(rotation=45)
    for i, v in enumerate(day_dist):
        plt.text(i, v + 20, str(v), ha='center', va='bottom', fontweight='bold')
    plt.tight_layout()
    plt.savefig('outputs/day_distribution.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("\n[OK] Day distribution plot saved")
    
    # ========== PATTERN 2: TOP SOURCE STATIONS ==========
    print("\n" + "=" * 70)
    print("PATTERN 2: TOP 20 SOURCE STATIONS")
    print("=" * 70)
    
    top_sources = df['Source_Station_Name'].value_counts().head(20)
    
    print("\nTop 20 source stations:")
    for i, (station, count) in enumerate(top_sources.items(), 1):
        percentage = (count / len(df)) * 100
        print("  " + str(i) + ". " + station + ": " + str(count) + " trains (" + str(round(percentage, 2)) + "%)")
    
    # Create bar plot for top source stations
    plt.figure(figsize=(12, 8))
    top_sources.plot(kind='barh', color='coral', edgecolor='black', linewidth=1)
    plt.title('Top 20 Source Stations by Train Count', fontsize=16, fontweight='bold')
    plt.xlabel('Number of Trains', fontsize=12)
    plt.ylabel('Station Name', fontsize=12)
    for i, v in enumerate(top_sources):
        plt.text(v + 5, i, str(v), va='center', fontweight='bold')
    plt.tight_layout()
    plt.savefig('outputs/top_source_stations.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("\n[OK] Top source stations plot saved")
    
    # ========== PATTERN 3: TOP DESTINATION STATIONS ==========
    print("\n" + "=" * 70)
    print("PATTERN 3: TOP 20 DESTINATION STATIONS")
    print("=" * 70)
    
    top_destinations = df['Destination_Station_Name'].value_counts().head(20)
    
    print("\nTop 20 destination stations:")
    for i, (station, count) in enumerate(top_destinations.items(), 1):
        percentage = (count / len(df)) * 100
        print("  " + str(i) + ". " + station + ": " + str(count) + " trains (" + str(round(percentage, 2)) + "%)")
    
    # Create bar plot for top destination stations
    plt.figure(figsize=(12, 8))
    top_destinations.plot(kind='barh', color='lightgreen', edgecolor='black', linewidth=1)
    plt.title('Top 20 Destination Stations by Train Count', fontsize=16, fontweight='bold')
    plt.xlabel('Number of Trains', fontsize=12)
    plt.ylabel('Station Name', fontsize=12)
    for i, v in enumerate(top_destinations):
        plt.text(v + 5, i, str(v), va='center', fontweight='bold')
    plt.tight_layout()
    plt.savefig('outputs/top_destination_stations.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("\n[OK] Top destination stations plot saved")
    
    # ========== PATTERN 4: BUSIEST ROUTES ==========
    print("\n" + "=" * 70)
    print("PATTERN 4: TOP 15 BUSIEST ROUTES")
    print("=" * 70)
    
    df['Route'] = df['Source_Station_Name'] + ' TO ' + df['Destination_Station_Name']
    route_counts = df.groupby('Route')['Train_No'].count().sort_values(ascending=False).head(15)
    
    print("\nTop 15 busiest routes:")
    for i, (route, count) in enumerate(route_counts.items(), 1):
        print("  " + str(i) + ". " + route + ": " + str(count) + " trains")
    
    # Create bar plot for busiest routes
    plt.figure(figsize=(12, 8))
    route_counts.plot(kind='barh', color='mediumpurple', edgecolor='black', linewidth=1)
    plt.title('Top 15 Busiest Routes', fontsize=16, fontweight='bold')
    plt.xlabel('Number of Trains', fontsize=12)
    plt.ylabel('Route', fontsize=11)
    for i, v in enumerate(route_counts):
        plt.text(v + 1, i, str(v), va='center', fontweight='bold')
    plt.tight_layout()
    plt.savefig('outputs/busiest_routes_pattern.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("\n[OK] Busiest routes plot saved")
    
    # ========== PATTERN 5: WEEKDAY vs WEEKEND ==========
    print("\n" + "=" * 70)
    print("PATTERN 5: WEEKDAY vs WEEKEND ANALYSIS")
    print("=" * 70)
    
    def categorize_day(day):
        return 'Weekend' if day in ['Saturday', 'Sunday'] else 'Weekday'
    
    df['Day_Category'] = df['days'].apply(categorize_day)
    weekday_weekend = df['Day_Category'].value_counts()
    
    print("\nWeekday vs Weekend distribution:")
    for category, count in weekday_weekend.items():
        percentage = (count / len(df)) * 100
        print("  " + category + ": " + str(count) + " trains (" + str(round(percentage, 2)) + "%)")
    
    # Create pie chart
    plt.figure(figsize=(10, 8))
    colors = ['#ff9999', '#66b3ff']
    explode = (0.05, 0.05)
    plt.pie(weekday_weekend, labels=weekday_weekend.index, autopct='%1.1f%%', 
            colors=colors, explode=explode, startangle=90, textprops={'fontsize': 12, 'fontweight': 'bold'})
    plt.title('Weekday vs Weekend Train Distribution', fontsize=16, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig('outputs/weekday_weekend_pie.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("\n[OK] Weekday vs Weekend pie chart saved")
    
    # ========== PATTERN ANALYSIS REPORT ==========
    print("\n" + "=" * 70)
    print("GENERATING PATTERN ANALYSIS REPORT")
    print("=" * 70)
    
    report_text = "PATTERN ANALYSIS REPORT TASK 3.1\n"
    report_text += "=" * 70 + "\n\n"
    report_text += "EXECUTIVE SUMMARY:\n"
    report_text += "-" * 70 + "\n"
    report_text += "Total records analyzed: " + str(len(df)) + "\n\n"
    report_text += "KEY PATTERNS IDENTIFIED:\n"
    report_text += "-" * 70 + "\n\n"
    report_text += "1. DAILY DISTRIBUTION PATTERN:\n"
    for day, count in day_dist.items():
        percentage = (count / len(df)) * 100
        report_text += "   - " + day + ": " + str(count) + " trains (" + str(round(percentage, 2)) + "%)\n"
    report_text += "\n"
    report_text += "2. PEAK DAY: " + day_dist.idxmax() + " with " + str(day_dist.max()) + " trains\n"
    report_text += "   LOWEST DAY: " + day_dist.idxmin() + " with " + str(day_dist.min()) + " trains\n\n"
    report_text += "3. TOP 5 SOURCE STATIONS:\n"
    for i, (station, count) in enumerate(top_sources.head(5).items(), 1):
        percentage = (count / len(df)) * 100
        report_text += "   " + str(i) + ". " + station + ": " + str(count) + " (" + str(round(percentage, 2)) + "%)\n"
    report_text += "\n"
    report_text += "4. TOP 5 DESTINATION STATIONS:\n"
    for i, (station, count) in enumerate(top_destinations.head(5).items(), 1):
        percentage = (count / len(df)) * 100
        report_text += "   " + str(i) + ". " + station + ": " + str(count) + " (" + str(round(percentage, 2)) + "%)\n"
    report_text += "\n"
    report_text += "5. BUSIEST ROUTE:\n"
    busiest_route = route_counts.index[0]
    busiest_count = route_counts.values[0]
    report_text += "   " + busiest_route + ": " + str(busiest_count) + " trains\n\n"
    report_text += "6. WEEKDAY vs WEEKEND PATTERN:\n"
    for category, count in weekday_weekend.items():
        percentage = (count / len(df)) * 100
        report_text += "   - " + category + ": " + str(count) + " trains (" + str(round(percentage, 2)) + "%)\n"
    report_text += "\n"
    report_text += "VISUALIZATIONS GENERATED:\n"
    report_text += "-" * 70 + "\n"
    report_text += "- day_distribution.png\n"
    report_text += "- top_source_stations.png\n"
    report_text += "- top_destination_stations.png\n"
    report_text += "- busiest_routes_pattern.png\n"
    report_text += "- weekday_weekend_pie.png\n"
    
    with open('outputs/pattern_analysis.txt', 'w', encoding='utf-8') as f:
        f.write(report_text)
    
    print("\n[OK] Pattern analysis report saved")
    
    print("\n" + "=" * 70)
    print("TASK 3.1 COMPLETED SUCCESSFULLY")
    print("=" * 70)
    print("\nGenerated Visualizations:")
    print("  1. outputs/day_distribution.png")
    print("  2. outputs/top_source_stations.png")
    print("  3. outputs/top_destination_stations.png")
    print("  4. outputs/busiest_routes_pattern.png")
    print("  5. outputs/weekday_weekend_pie.png")

except FileNotFoundError:
    print("\nERROR: Railway_info.csv not found!")
except Exception as e:
    print("\nERROR: " + str(e))
