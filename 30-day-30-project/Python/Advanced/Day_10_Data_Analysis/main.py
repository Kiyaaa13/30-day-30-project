# Day 10: Data Analysis Dashboard - main.py

import pandas as pd
import matplotlib.pyplot as plt
import os

def create_sample_data():
    """Create sample CSV data"""
    data = {
        'Date': pd.date_range('2026-01-01', periods=10),
        'Sales': [100, 150, 120, 200, 180, 220, 190, 250, 280, 300],
        'Expenses': [50, 60, 55, 80, 75, 90, 85, 100, 110, 120],
        'Region': ['North', 'South', 'North', 'East', 'West', 'North', 'South', 'East', 'West', 'North']
    }
    df = pd.DataFrame(data)
    df.to_csv('sales_data.csv', index=False)
    return df


def analyze_data(csv_file='sales_data.csv'):
    """Load and analyze CSV data"""
    
    try:
        df = pd.read_csv(csv_file)
    except FileNotFoundError:
        print("📁 File not found, creating sample data...")
        df = create_sample_data()
    
    # Display basic info
    print("\n" + "=" * 60)
    print("               📊 DATA ANALYSIS DASHBOARD 📊")
    print("=" * 60)
    
    print("\n📋 First 5 rows:")
    print(df.head())
    
    print("\n📈 Statistics:")
    print(df[['Sales', 'Expenses']].describe().round(2))
    
    print("\n🗺️ Regional Breakdown:")
    regional_sales = df.groupby('Region')['Sales'].sum()
    for region, sales in regional_sales.items():
        print(f"  {region}: ${sales}")
    
    # Calculate profit
    df['Profit'] = df['Sales'] - df['Expenses']
    
    print("\n💵 Profit Analysis:")
    print(f"  Total Profit: ${df['Profit'].sum()}")
    print(f"  Average Profit: ${df['Profit'].mean():.2f}")
    print(f"  Best Day: ${df['Profit'].max()}")
    print(f"  Worst Day: ${df['Profit'].min()}")
    
    # Create visualizations
    create_charts(df)


def create_charts(df):
    """Create visualization charts"""
    
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    fig.suptitle('Sales Analysis Dashboard', fontsize=16)
    
    # Plot 1: Sales trend
    axes[0, 0].plot(df['Date'].dt.day, df['Sales'], marker='o', color='blue', linewidth=2)
    axes[0, 0].set_title('Sales Trend')
    axes[0, 0].set_xlabel('Day')
    axes[0, 0].set_ylabel('Sales ($)')
    axes[0, 0].grid(True, alpha=0.3)
    
    # Plot 2: Sales vs Expenses
    x = range(len(df))
    width = 0.35
    axes[0, 1].bar([i - width/2 for i in x], df['Sales'], width, label='Sales', alpha=0.8)
    axes[0, 1].bar([i + width/2 for i in x], df['Expenses'], width, label='Expenses', alpha=0.8)
    axes[0, 1].set_title('Sales vs Expenses')
    axes[0, 1].set_ylabel('Amount ($)')
    axes[0, 1].legend()
    
    # Plot 3: Profit
    colors = ['green' if p > 0 else 'red' for p in df['Profit']]
    axes[1, 0].bar(range(len(df)), df['Profit'], color=colors, alpha=0.7)
    axes[1, 0].set_title('Daily Profit')
    axes[1, 0].set_ylabel('Profit ($)')
    axes[1, 0].axhline(y=0, color='black', linestyle='-', linewidth=0.5)
    
    # Plot 4: Regional breakdown
    regional = df.groupby('Region')['Sales'].sum()
    colors_pie = plt.cm.Set3(range(len(regional)))
    axes[1, 1].pie(regional, labels=regional.index, autopct='%1.1f%%', colors=colors_pie)
    axes[1, 1].set_title('Sales by Region')
    
    plt.tight_layout()
    plt.savefig('sales_analysis.png', dpi=100)
    print("\n✅ Dashboard saved as 'sales_analysis.png'")
    print("   Ready to share! 📈")


if __name__ == "__main__":
    analyze_data()
