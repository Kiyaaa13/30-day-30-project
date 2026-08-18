# Day 10: Data Analysis Dashboard - Code + Cheatsheet

## 📝 Code (main.py)

```python
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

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
        print("File not found, creating sample data...")
        df = create_sample_data()
    
    # Display basic info
    print("\n" + "=" * 60)
    print("               📊 DATA ANALYSIS 📊")
    print("=" * 60)
    
    print("\n📋 Data Overview:")
    print(df.head())
    
    print("\n📈 Statistics:")
    print(df[['Sales', 'Expenses']].describe())
    
    print("\n💰 Regional Breakdown:")
    print(df.groupby('Region')['Sales'].sum())
    
    # Calculate profit
    df['Profit'] = df['Sales'] - df['Expenses']
    
    print("\n💵 Total Profit:", df['Profit'].sum())
    print("Average Profit:", df['Profit'].mean())
    
    # Create visualizations
    plot_data(df)


def plot_data(df):
    """Create visualization charts"""
    
    # Create figure with subplots
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    
    # Plot 1: Sales trend
    axes[0, 0].plot(df['Date'], df['Sales'], marker='o', color='blue')
    axes[0, 0].set_title('Sales Trend')
    axes[0, 0].set_xlabel('Date')
    axes[0, 0].set_ylabel('Sales ($)')
    
    # Plot 2: Sales vs Expenses
    axes[0, 1].bar(range(len(df)), df['Sales'], label='Sales', alpha=0.7)
    axes[0, 1].bar(range(len(df)), df['Expenses'], label='Expenses', alpha=0.7)
    axes[0, 1].set_title('Sales vs Expenses')
    axes[0, 1].legend()
    
    # Plot 3: Profit
    axes[1, 0].plot(df['Date'], df['Profit'], marker='s', color='green')
    axes[1, 0].set_title('Profit Trend')
    axes[1, 0].fill_between(range(len(df)), df['Profit'], alpha=0.3)
    
    # Plot 4: Regional breakdown
    regional = df.groupby('Region')['Sales'].sum()
    axes[1, 1].pie(regional, labels=regional.index, autopct='%1.1f%%')
    axes[1, 1].set_title('Sales by Region')
    
    plt.tight_layout()
    plt.savefig('sales_analysis.png')
    print("\n✅ Chart saved as 'sales_analysis.png'")
    plt.show()


if __name__ == "__main__":
    analyze_data()
```

---

## 🎯 Key Concepts

| Concept | What | Example |
|---------|------|---------|
| `pandas` | Data manipulation | `pd.read_csv()`, `df.groupby()` |
| `matplotlib` | Data visualization | `plt.plot()`, `plt.bar()` |
| DataFrame | Tabular data | Column-based structure |
| `.describe()` | Quick statistics | Mean, std, min, max, etc |
| `.groupby()` | Group & aggregate | `df.groupby('Region').sum()` |

---

## 📚 Pandas Cheatsheet

```python
import pandas as pd

# Load data
df = pd.read_csv('file.csv')
df = pd.read_excel('file.xlsx')

# View data
df.head()          # First 5 rows
df.info()          # Data types
df.describe()      # Statistics

# Manipulation
df['new_col'] = df['col1'] + df['col2']
df.groupby('col').sum()
df[df['col'] > 100]  # Filter

# Save
df.to_csv('output.csv')
```

---

## 💡 Video Script (30 sec)

1. "Hari 10: Data Analysis dengan Pandas! 📊" (2s)
2. [Demo: load CSV] (5s)
3. "groupby() untuk aggregation + matplotlib untuk charts" (15s)
4. [Show final dashboard] (8s)

---

## 🛠️ Setup

```bash
pip install pandas matplotlib numpy
```
