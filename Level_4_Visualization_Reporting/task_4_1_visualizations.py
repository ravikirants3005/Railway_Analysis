import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Task 4.1: Comprehensive Visualizations
print("=" * 70)
print("TASK 4.1: COMPREHENSIVE VISUALIZATIONS")
print("=" * 70)

try:
    # Load the dataset
    df = pd.read_csv('../Railway_info.csv')
    
    # Standardize station names
    df['Source_Station_Name'] = df['Source_Station_Name'].str.upper()
    df['Destination_Station_Name'] = df['Destination_Station_Name'].str.upper()
    
    # Set style
    sns.set_style("whitegrid")
    plt.rcParams['figure.figsize'] = (14, 8)
    
    print("\n[DONE] Dataset loaded successfully!")
    print("Generating comprehensive visualizations...")
    
    # ========== VIZ 1: DAY-WISE DISTRIBUTION ==========
    print("\n1. Creating day-wise distribution chart...")
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    day_dist = df['days'].value_counts().reindex(day_order)
    
    fig, ax = plt.subplots(figsize=(12, 6))
    bars = ax.bar(range(len(day_dist)), day_dist.values, color='steelblue', edgecolor='black', linewidth=1.5)
    ax.set_xticks(range(len(day_dist)))
    ax.set_xticklabels(day_order, rotation=45, ha='right')
    ax.set_title('Train Distribution by Day of Week', fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel('Day of Week', fontsize=12, fontweight='bold')
    ax.set_ylabel('Number of Trains', fontsize=12, fontweight='bold')
    ax.grid(axis='y', alpha=0.3)
    
    for i, (bar, val) in enumerate(zip(bars, day_dist.values)):
        ax.text(i, val + 20, str(val), ha='center', va='bottom', fontweight='bold', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('visualizations/01_day_wise_distribution.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("   [OK] Saved: 01_day_wise_distribution.png")
    
    # ========== VIZ 2: TOP 15 SOURCE STATIONS ==========
    print("\n2. Creating top source stations chart...")
    top_sources = df['Source_Station_Name'].value_counts().head(15)
    
    fig, ax = plt.subplots(figsize=(12, 8))
    y_pos = np.arange(len(top_sources))
    ax.barh(y_pos, top_sources.values, color='coral', edgecolor='black', linewidth=1.2)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(top_sources.index, fontsize=10)
    ax.set_title('Top 15 Source Stations by Train Count', fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel('Number of Trains', fontsize=12, fontweight='bold')
    ax.invert_yaxis()
    ax.grid(axis='x', alpha=0.3)
    
    for i, v in enumerate(top_sources.values):
        ax.text(v + 5, i, str(v), va='center', fontweight='bold', fontsize=9)
    
    plt.tight_layout()
    plt.savefig('visualizations/02_top_source_stations.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("   [OK] Saved: 02_top_source_stations.png")
    
    # ========== VIZ 3: TOP 15 DESTINATION STATIONS ==========
    print("\n3. Creating top destination stations chart...")
    top_destinations = df['Destination_Station_Name'].value_counts().head(15)
    
    fig, ax = plt.subplots(figsize=(12, 8))
    y_pos = np.arange(len(top_destinations))
    ax.barh(y_pos, top_destinations.values, color='lightgreen', edgecolor='black', linewidth=1.2)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(top_destinations.index, fontsize=10)
    ax.set_title('Top 15 Destination Stations by Train Count', fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel('Number of Trains', fontsize=12, fontweight='bold')
    ax.invert_yaxis()
    ax.grid(axis='x', alpha=0.3)
    
    for i, v in enumerate(top_destinations.values):
        ax.text(v + 5, i, str(v), va='center', fontweight='bold', fontsize=9)
    
    plt.tight_layout()
    plt.savefig('visualizations/03_top_destination_stations.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("   [OK] Saved: 03_top_destination_stations.png")
    
    # ========== VIZ 4: WEEKDAY vs WEEKEND PIE CHART ==========
    print("\n4. Creating weekday vs weekend pie chart...")
    
    def categorize_day(day):
        return 'Weekend' if day in ['Saturday', 'Sunday'] else 'Weekday'
    
    df['Day_Category'] = df['days'].apply(categorize_day)
    weekday_weekend = df['Day_Category'].value_counts()
    
    fig, ax = plt.subplots(figsize=(10, 8))
    colors = ['#ff9999', '#66b3ff']
    explode = (0.1, 0.05)
    wedges, texts, autotexts = ax.pie(weekday_weekend, labels=weekday_weekend.index, autopct='%1.1f%%',
                                        colors=colors, explode=explode, startangle=90,
                                        textprops={'fontsize': 12, 'fontweight': 'bold'})
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontsize(14)
        autotext.set_fontweight('bold')
    
    ax.set_title('Weekday vs Weekend Train Distribution', fontsize=16, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig('visualizations/04_weekday_weekend_pie.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("   [OK] Saved: 04_weekday_weekend_pie.png")
    
    # ========== VIZ 5: TREND LINE CHART ==========
    print("\n5. Creating train trends line chart...")
    
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(range(len(day_dist)), day_dist.values, marker='o', linewidth=3, markersize=10, 
            color='darkblue', markerfacecolor='red', markeredgecolor='darkblue', markeredgewidth=2)
    ax.set_xticks(range(len(day_dist)))
    ax.set_xticklabels(day_order, rotation=45, ha='right')
    ax.set_title('Train Distribution Trend Across Days of Week', fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel('Day of Week', fontsize=12, fontweight='bold')
    ax.set_ylabel('Number of Trains', fontsize=12, fontweight='bold')
    ax.grid(True, alpha=0.3)
    
    for i, val in enumerate(day_dist.values):
        ax.text(i, val + 15, str(val), ha='center', va='bottom', fontweight='bold', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('visualizations/05_trends_chart.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("   [OK] Saved: 05_trends_chart.png")
    
    # ========== VIZ 6: HEATMAP OF TOP ROUTES ==========
    print("\n6. Creating heatmap of route frequency...")
    
    top_stations = df['Source_Station_Name'].value_counts().head(10).index
    df_filtered = df[(df['Source_Station_Name'].isin(top_stations)) & 
                     (df['Destination_Station_Name'].isin(top_stations))]
    
    route_matrix = pd.crosstab(df_filtered['Source_Station_Name'], 
                               df_filtered['Destination_Station_Name'])
    
    fig, ax = plt.subplots(figsize=(14, 10))
    sns.heatmap(route_matrix, annot=True, fmt='d', cmap='YlOrRd', ax=ax, 
                cbar_kws={'label': 'Number of Trains'}, linewidths=0.5, linecolor='gray')
    ax.set_title('Route Frequency Heatmap (Top 10 Stations)', fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel('Destination Station', fontsize=12, fontweight='bold')
    ax.set_ylabel('Source Station', fontsize=12, fontweight='bold')
    plt.xticks(rotation=45, ha='right')
    plt.yticks(rotation=0)
    plt.tight_layout()
    plt.savefig('visualizations/06_route_heatmap.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("   [OK] Saved: 06_route_heatmap.png")
    
    # ========== VIZ 7: TOP 10 BUSIEST ROUTES ==========
    print("\n7. Creating top busiest routes chart...")
    
    df['Route'] = df['Source_Station_Name'] + ' TO ' + df['Destination_Station_Name']
    route_counts = df.groupby('Route')['Train_No'].count().sort_values(ascending=False).head(10)
    
    fig, ax = plt.subplots(figsize=(12, 8))
    y_pos = np.arange(len(route_counts))
    ax.barh(y_pos, route_counts.values, color='mediumpurple', edgecolor='black', linewidth=1.2)
    ax.set_yticks(y_pos)
    ax.set_yticklabels([route[:40] + '...' if len(route) > 40 else route for route in route_counts.index], fontsize=10)
    ax.set_title('Top 10 Busiest Routes', fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel('Number of Trains', fontsize=12, fontweight='bold')
    ax.invert_yaxis()
    ax.grid(axis='x', alpha=0.3)
    
    for i, v in enumerate(route_counts.values):
        ax.text(v + 2, i, str(v), va='center', fontweight='bold', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('visualizations/07_top_busiest_routes.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("   [OK] Saved: 07_top_busiest_routes.png")
    
    # ========== VIZ 8: DISTRIBUTION BY DAY - BOX PLOT ==========
    print("\n8. Creating day distribution comparison chart...")
    
    day_data = []
    day_labels = []
    for day in day_order:
        day_count = len(df[df['days'] == day])
        day_data.append(day_count)
        day_labels.append(day)
    
    fig, ax = plt.subplots(figsize=(12, 6))
    colors_list = ['#ff9999' if day in ['Saturday', 'Sunday'] else '#66b3ff' for day in day_labels]
    bars = ax.bar(range(len(day_labels)), day_data, color=colors_list, edgecolor='black', linewidth=1.5)
    ax.set_xticks(range(len(day_labels)))
    ax.set_xticklabels(day_labels, rotation=45, ha='right')
    ax.set_title('Train Distribution: Weekday vs Weekend Comparison', fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel('Day of Week', fontsize=12, fontweight='bold')
    ax.set_ylabel('Number of Trains', fontsize=12, fontweight='bold')
    ax.axhline(y=np.mean(day_data), color='red', linestyle='--', linewidth=2, label='Average: ' + str(round(np.mean(day_data), 1)))
    ax.legend(fontsize=11)
    ax.grid(axis='y', alpha=0.3)
    
    for i, (bar, val) in enumerate(zip(bars, day_data)):
        ax.text(i, val + 20, str(val), ha='center', va='bottom', fontweight='bold', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('visualizations/08_day_comparison.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("   [OK] Saved: 08_day_comparison.png")
    
    print("\n" + "=" * 70)
    print("ALL VISUALIZATIONS CREATED SUCCESSFULLY")
    print("=" * 70)
    print("\nGenerated Visualizations:")
    print("  1. 01_day_wise_distribution.png")
    print("  2. 02_top_source_stations.png")
    print("  3. 03_top_destination_stations.png")
    print("  4. 04_weekday_weekend_pie.png")
    print("  5. 05_trends_chart.png")
    print("  6. 06_route_heatmap.png")
    print("  7. 07_top_busiest_routes.png")
    print("  8. 08_day_comparison.png")
    
    print("\n" + "=" * 70)
    print("TASK 4.1 COMPLETED SUCCESSFULLY")
    print("=" * 70)

except FileNotFoundError:
    print("\nERROR: Railway_info.csv not found!")
except Exception as e:
    print("\nERROR: " + str(e))
