import pandas as pd
import matplotlib.pyplot as plt
import os
import utils

def main():
    # Setup Paths
    script_dir = os.path.dirname(os.path.abspath(__file__))
    dataset_file = os.path.join(script_dir, 'data/customers-100000.csv')
    fig_dir = os.path.join(script_dir, 'fig')
    out_dir = os.path.join(script_dir, 'outputs')
    
    # Ensure output directory exists
    os.makedirs(out_dir, exist_ok=True)

    print("Loading Dataset...")
    try:
        df = pd.read_csv(dataset_file)
    except FileNotFoundError:
        print(f"Error: Could not find {dataset_file}.")
        return
        
    total_customers = len(df)
    print(f"Dataset loaded successfully with {total_customers} records.\n")

    # =====================================================================
    # Question 1: How has customer acquisition trended over the years?
    # =====================================================================
    print("Analyzing Q1: Customer Acquisition Trend...")
    
    # Data Preparation: Convert to datetime and extract the year
    df['Subscription Date'] = pd.to_datetime(df['Subscription Date'], errors='coerce')
    df['Subscription Year'] = df['Subscription Date'].dt.year
    
    # Group by year and count
    yearly_growth = df.groupby('Subscription Year').size().sort_index()
    
    # Visualization
    plt.figure(figsize=(10, 5))
    yearly_growth.plot(kind='line', marker='o', color='purple', linewidth=2)
    plt.title('Total Customer Subscriptions per Year')
    plt.xlabel('Year')
    plt.ylabel('Number of Subscriptions')
    plt.grid(True, linestyle='--', alpha=0.6)
    
    # Save using utils
    q1_path = os.path.join(fig_dir, 'q1_yearly_trend.png')
    utils.save_plot(plt, q1_path)

    # =====================================================================
    # Question 2: Which top 10 countries represent our largest customer bases?
    # =====================================================================
    print("\nAnalyzing Q2: Top Regional Markets...")
    
    # Data Preparation: Group by Country, count, and get top 10
    top_countries = df['Country'].value_counts().head(10)
    
    # Export compact table to CSV
    export_path = os.path.join(out_dir, 'top_regions.csv')
    top_countries.to_csv(export_path, header=['Total Customers'])
    print(f"Data exported to: {export_path}")
    
    # Use utils to calculate a percentage insight
    top_country_name = top_countries.index[0]
    top_country_count = top_countries.iloc[0]
    top_pct = utils.calculate_percent(top_country_count, total_customers)
    print(f"Insight: {top_country_name} alone accounts for {top_pct} of all global customers.")

    # Visualization
    plt.figure(figsize=(10, 6))
    top_countries.plot(kind='bar', color='coral', edgecolor='black')
    plt.title('Top 10 Countries by Customer Base')
    plt.xlabel('Country')
    plt.ylabel('Total Customers')
    plt.xticks(rotation=45, ha='right')
    
    # Save using utils
    q2_path = os.path.join(fig_dir, 'q2_top_countries.png')
    utils.save_plot(plt, q2_path)

    # =====================================================================
    # Question 3: Which companies have the most employees subscribed?
    # =====================================================================
    print("\nAnalyzing Q3: Top B2B Key Accounts...")
    
    # Data Preparation: Group by Company, count, and get top 10
    top_companies = df['Company'].value_counts().head(10)
    
    # Visualization (Horizontal bar chart for long company names)
    plt.figure(figsize=(10, 6))
    top_companies.sort_values().plot(kind='barh', color='teal', edgecolor='black')
    plt.title('Top 10 B2B Key Accounts (Subscribers per Company)')
    plt.xlabel('Number of Employees Subscribed')
    plt.ylabel('Company Name')
    
    # Save using utils
    q3_path = os.path.join(fig_dir, 'q3_top_companies.png')
    utils.save_plot(plt, q3_path)
    
    print("\nAnalysis Complete! Check the 'fig' and 'outputs' folders.")

if __name__ == "__main__":
    main()