import pandas as pd
import numpy as np

# Task 3.2: Correlation and Insights
print("=" * 70)
print("TASK 3.2: ADVANCED ANALYSIS AND INSIGHTS")
print("=" * 70)

try:
    # Load the dataset
    df = pd.read_csv('../Railway_info.csv')
    
    # Standardize station names
    df['Source_Station_Name'] = df['Source_Station_Name'].str.upper()
    df['Destination_Station_Name'] = df['Destination_Station_Name'].str.upper()
    
    # Add day category
    def categorize_day(day):
        return 'Weekend' if day in ['Saturday', 'Sunday'] else 'Weekday'
    
    df['Day_Category'] = df['days'].apply(categorize_day)
    
    print("\n[DONE] Dataset loaded successfully!")
    print("Total records: " + str(len(df)))
    
    # ========== INSIGHT 1: PEAK OPERATING DAYS ==========
    print("\n" + "=" * 70)
    print("INSIGHT 1: PEAK OPERATING DAYS ANALYSIS")
    print("=" * 70)
    
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    day_counts = df['days'].value_counts().reindex(day_order)
    peak_day = day_counts.idxmax()
    peak_count = day_counts.max()
    low_day = day_counts.idxmin()
    low_count = day_counts.min()
    
    print("\nPeak Operating Day: " + peak_day + " with " + str(peak_count) + " trains")
    print("Lowest Operating Day: " + low_day + " with " + str(low_count) + " trains")
    print("Difference: " + str(peak_count - low_count) + " trains")
    print("Variance: " + str(round(((peak_count - low_count) / low_count) * 100, 2)) + "%")
    
    # ========== INSIGHT 2: WEEKDAY vs WEEKEND ==========
    print("\n" + "=" * 70)
    print("INSIGHT 2: WEEKDAY vs WEEKEND DISTRIBUTION")
    print("=" * 70)
    
    weekday_weekend = df['Day_Category'].value_counts()
    
    print("\nWeekday vs Weekend Analysis:")
    for category, count in weekday_weekend.items():
        percentage = (count / len(df)) * 100
        print("  " + category + ": " + str(count) + " trains (" + str(round(percentage, 2)) + "%)")
    
    weekday_pct = (weekday_weekend.get('Weekday', 0) / len(df)) * 100
    weekend_pct = (weekday_weekend.get('Weekend', 0) / len(df)) * 100
    
    print("\nKey Finding: Weekdays carry " + str(round(weekday_pct - weekend_pct, 2)) + "% more trains than weekends")
    
    # ========== INSIGHT 3: STATION ACTIVITY ANALYSIS ==========
    print("\n" + "=" * 70)
    print("INSIGHT 3: BUSIEST STATIONS (Source + Destination Combined)")
    print("=" * 70)
    
    sources = df['Source_Station_Name'].value_counts()
    destinations = df['Destination_Station_Name'].value_counts()
    all_stations = sources.add(destinations, fill_value=0).sort_values(ascending=False)
    
    print("\nTop 10 Busiest Stations (Combined):")
    for i, (station, count) in enumerate(all_stations.head(10).items(), 1):
        percentage = (count / all_stations.sum()) * 100
        print("  " + str(i) + ". " + station + ": " + str(int(count)) + " total movements (" + str(round(percentage, 2)) + "%)")
    
    # ========== INSIGHT 4: ROUTE ANALYSIS ==========
    print("\n" + "=" * 70)
    print("INSIGHT 4: ROUTE NETWORK ANALYSIS")
    print("=" * 70)
    
    df['Route'] = df['Source_Station_Name'] + ' TO ' + df['Destination_Station_Name']
    total_routes = df['Route'].nunique()
    unique_sources = df['Source_Station_Name'].nunique()
    unique_destinations = df['Destination_Station_Name'].nunique()
    
    print("\nRoute Network Statistics:")
    print("  Total unique routes: " + str(total_routes))
    print("  Unique source stations: " + str(unique_sources))
    print("  Unique destination stations: " + str(unique_destinations))
    print("  Total records: " + str(len(df)))
    
    # Calculate network density
    network_density = (total_routes / (unique_sources * unique_destinations)) * 100
    print("\nNetwork Density: " + str(round(network_density, 2)) + "%")
    print("(Percentage of all possible connections that are actually used)")
    
    # ========== INSIGHT 5: TRAFFIC STATISTICS ==========
    print("\n" + "=" * 70)
    print("INSIGHT 5: TRAFFIC STATISTICS AND AVERAGES")
    print("=" * 70)
    
    avg_trains_per_day = len(df) / 7
    avg_trains_per_source = len(df) / unique_sources
    avg_trains_per_destination = len(df) / unique_destinations
    avg_trains_per_route = len(df) / total_routes
    
    print("\nAverage Traffic Metrics:")
    print("  Avg trains per day: " + str(round(avg_trains_per_day, 2)))
    print("  Avg trains per source station: " + str(round(avg_trains_per_source, 2)))
    print("  Avg trains per destination: " + str(round(avg_trains_per_destination, 2)))
    print("  Avg trains per route: " + str(round(avg_trains_per_route, 2)))
    
    # ========== INSIGHT 6: CONCENTRATION ANALYSIS ==========
    print("\n" + "=" * 70)
    print("INSIGHT 6: TRAFFIC CONCENTRATION ANALYSIS")
    print("=" * 70)
    
    top5_sources = sources.head(5).sum()
    top10_sources = sources.head(10).sum()
    top20_sources = sources.head(20).sum()
    
    print("\nTraffic Concentration from Top Source Stations:")
    print("  Top 5 stations: " + str(int(top5_sources)) + " trains (" + str(round((top5_sources / len(df)) * 100, 2)) + "%)")
    print("  Top 10 stations: " + str(int(top10_sources)) + " trains (" + str(round((top10_sources / len(df)) * 100, 2)) + "%)")
    print("  Top 20 stations: " + str(int(top20_sources)) + " trains (" + str(round((top20_sources / len(df)) * 100, 2)) + "%)")
    
    print("\nKey Finding: " + str(round((top5_sources / len(df)) * 100, 2)) + "% of all trains originate from just 5 stations")
    print("This indicates high concentration of traffic at major hubs")
    
    # ========== INSIGHT 7: ROUTE EFFICIENCY ==========
    print("\n" + "=" * 70)
    print("INSIGHT 7: ROUTE EFFICIENCY ANALYSIS")
    print("=" * 70)
    
    route_freq = df.groupby('Route')['Train_No'].count().sort_values(ascending=False)
    single_train_routes = (route_freq == 1).sum()
    multi_train_routes = (route_freq > 1).sum()
    
    print("\nRoute Utilization Pattern:")
    print("  Single train routes: " + str(single_train_routes) + " (" + str(round((single_train_routes / total_routes) * 100, 2)) + "%)")
    print("  Multi-train routes: " + str(multi_train_routes) + " (" + str(round((multi_train_routes / total_routes) * 100, 2)) + "%)")
    print("  Max trains on single route: " + str(route_freq.max()))
    
    print("\nKey Finding: " + str(round((single_train_routes / total_routes) * 100, 2)) + "% of routes have only 1 train")
    
    # ========== COMPREHENSIVE INSIGHTS REPORT ==========
    print("\n" + "=" * 70)
    print("GENERATING COMPREHENSIVE INSIGHTS REPORT")
    print("=" * 70)
    
    insights_report = "ADVANCED ANALYSIS AND INSIGHTS REPORT TASK 3.2\n"
    insights_report += "=" * 70 + "\n\n"
    insights_report += "EXECUTIVE SUMMARY:\n"
    insights_report += "-" * 70 + "\n"
    insights_report += "This report provides comprehensive insights into railway network patterns\n"
    insights_report += "and traffic distribution based on analysis of 11,113 train records.\n\n"
    insights_report += "KEY FINDINGS:\n"
    insights_report += "-" * 70 + "\n\n"
    insights_report += "1. PEAK OPERATIONS:\n"
    insights_report += "   Peak Day: " + peak_day + " (" + str(peak_count) + " trains)\n"
    insights_report += "   Low Day: " + low_day + " (" + str(low_count) + " trains)\n"
    insights_report += "   Variance: " + str(round(((peak_count - low_count) / low_count) * 100, 2)) + "%\n\n"
    insights_report += "2. WEEKDAY vs WEEKEND:\n"
    insights_report += "   Weekday trains: " + str(weekday_weekend.get('Weekday', 0)) + " (" + str(round(weekday_pct, 2)) + "%)\n"
    insights_report += "   Weekend trains: " + str(weekday_weekend.get('Weekend', 0)) + " (" + str(round(weekend_pct, 2)) + "%)\n"
    insights_report += "   Difference: " + str(round(weekday_pct - weekend_pct, 2)) + " percentage points\n\n"
    insights_report += "3. NETWORK STRUCTURE:\n"
    insights_report += "   Total unique routes: " + str(total_routes) + "\n"
    insights_report += "   Source stations: " + str(unique_sources) + "\n"
    insights_report += "   Destination stations: " + str(unique_destinations) + "\n"
    insights_report += "   Network density: " + str(round(network_density, 2)) + "%\n\n"
    insights_report += "4. TRAFFIC AVERAGES:\n"
    insights_report += "   Avg trains per day: " + str(round(avg_trains_per_day, 2)) + "\n"
    insights_report += "   Avg trains per source: " + str(round(avg_trains_per_source, 2)) + "\n"
    insights_report += "   Avg trains per route: " + str(round(avg_trains_per_route, 2)) + "\n\n"
    insights_report += "5. TRAFFIC CONCENTRATION:\n"
    insights_report += "   Top 5 source stations: " + str(round((top5_sources / len(df)) * 100, 2)) + "% of traffic\n"
    insights_report += "   Top 10 source stations: " + str(round((top10_sources / len(df)) * 100, 2)) + "% of traffic\n"
    insights_report += "   Top 20 source stations: " + str(round((top20_sources / len(df)) * 100, 2)) + "% of traffic\n\n"
    insights_report += "6. ROUTE EFFICIENCY:\n"
    insights_report += "   Single train routes: " + str(round((single_train_routes / total_routes) * 100, 2)) + "%\n"
    insights_report += "   Multi-train routes: " + str(round((multi_train_routes / total_routes) * 100, 2)) + "%\n"
    insights_report += "   Max trains per route: " + str(route_freq.max()) + "\n\n"
    insights_report += "STRATEGIC RECOMMENDATIONS:\n"
    insights_report += "-" * 70 + "\n"
    insights_report += "1. Focus capacity planning on peak days (" + peak_day + ")\n"
    insights_report += "2. Optimize major hubs (CST-MUMBAI, SEALDAH, etc.)\n"
    insights_report += "3. Consider load balancing on low-utilization routes\n"
    insights_report += "4. Strengthen weekend connectivity to match weekday capacity\n"
    insights_report += "5. Evaluate profitability of single-train routes\n\n"
    insights_report += "END OF REPORT\n"
    
    with open('outputs/insights_report.txt', 'w', encoding='utf-8') as f:
        f.write(insights_report)
    
    print("\n[OK] Comprehensive insights report saved")
    
    print("\n" + "=" * 70)
    print("TASK 3.2 COMPLETED SUCCESSFULLY")
    print("=" * 70)
    print("\nGenerated Files:")
    print("  1. outputs/insights_report.txt")

except FileNotFoundError:
    print("\nERROR: Railway_info.csv not found!")
except Exception as e:
    print("\nERROR: " + str(e))
