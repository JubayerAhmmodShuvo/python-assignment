#!/usr/bin/env python3
"""
CYB810: Analytics for Security and Privacy
Lab Activity - Week 4
Data Analytics Using Python Libraries, Pandas and Matplotlib

This script performs comprehensive data analysis on the cars.csv dataset
using Pandas, NumPy, Seaborn, and Matplotlib libraries.

Author: [Your Name]
Date: [Current Date]
"""

# Task 1: Import the libraries
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
sns.set(color_codes=True)

# Set style for better visualizations
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

def main():
    """
    Main function to execute all lab tasks
    """
    print("=" * 60)
    print("CYB810: Analytics for Security and Privacy")
    print("Lab Activity - Week 4 - Data Analytics")
    print("=" * 60)
    
    # Task 2: Load the dataset using pandas read_csv() function
    print("\nTask 2: Loading the dataset...")
    try:
        car = pd.read_csv("cars.csv")
        print("✓ Dataset loaded successfully!")
        print(f"Dataset shape: {car.shape}")
    except FileNotFoundError:
        print("❌ Error: cars.csv file not found in current directory")
        return
    except Exception as e:
        print(f"❌ Error loading dataset: {e}")
        return
    
    # Task 3: Display the head of the dataset using the head() function
    print("\n" + "="*50)
    print("Task 3: Display the head of the dataset")
    print("="*50)
    print(car.head())
    
    # Task 4: Display the bottom 5 rows from the dataset using the tail() function
    print("\n" + "="*50)
    print("Task 4: Display the bottom 5 rows of the dataset")
    print("="*50)
    print(car.tail())
    
    # Task 5: Print summary statistics of the dataset using the describe() function
    print("\n" + "="*50)
    print("Task 5: Summary statistics of the dataset")
    print("="*50)
    print(car.describe())
    
    # Task 6: Plot a histogram for all the variables
    print("\n" + "="*50)
    print("Task 6: Creating histograms for all variables")
    print("="*50)
    create_histograms(car)
    
    # Task 7: Box plot to visualize the relationship between disp and hp
    print("\n" + "="*50)
    print("Task 7: Creating box plot for disp vs hp")
    print("="*50)
    create_box_plot(car)
    
    # Task 8: Build a pair plot using the seaborn library
    print("\n" + "="*50)
    print("Task 8: Creating pair plot using seaborn")
    print("="*50)
    create_pair_plot(car)
    
    # Task 9: Print the total number of duplicate rows
    print("\n" + "="*50)
    print("Task 9: Checking for duplicate rows")
    print("="*50)
    duplicate_count = car.duplicated().sum()
    print(f"Total number of duplicate rows: {duplicate_count}")
    
    # Task 12: Remove the duplicate rows using the drop_duplicates() function
    print("\n" + "="*50)
    print("Task 12: Removing duplicate rows")
    print("="*50)
    car_cleaned = car.drop_duplicates()
    print(f"Rows before removing duplicates: {len(car)}")
    print(f"Rows after removing duplicates: {len(car_cleaned)}")
    print(f"Duplicates removed: {len(car) - len(car_cleaned)}")
    
    # Task 13: Drop the missing values from the dataset
    print("\n" + "="*50)
    print("Task 13: Dropping missing values")
    print("="*50)
    car_no_missing = car_cleaned.dropna()
    print(f"Rows before dropping missing values: {len(car_cleaned)}")
    print(f"Rows after dropping missing values: {len(car_no_missing)}")
    print(f"Rows with missing values removed: {len(car_cleaned) - len(car_no_missing)}")
    
    # Task 14: Find the null values
    print("\n" + "="*50)
    print("Task 14: Finding null values")
    print("="*50)
    null_counts = car.isnull().sum()
    print("Null values in each column:")
    print(null_counts)
    
    # Task 15: Drop the missing values (redundant with Task 13, but included as per assignment)
    print("\n" + "="*50)
    print("Task 15: Dropping missing values (redundant)")
    print("="*50)
    car_final = car.dropna()
    print(f"Final dataset shape after cleaning: {car_final.shape}")
    
    # Task 16: Plot a histogram to find the number of cars per brand
    print("\n" + "="*50)
    print("Task 16: Creating histogram for cars per brand")
    print("="*50)
    create_brand_histogram(car_final)
    
    print("\n" + "="*60)
    print("Lab Activity Completed Successfully!")
    print("="*60)

def create_histograms(data):
    """
    Task 6: Create histograms for all numeric variables
    """
    # Select only numeric columns
    numeric_cols = data.select_dtypes(include=[np.number]).columns
    
    # Create subplots
    fig, axes = plt.subplots(3, 4, figsize=(16, 12))
    fig.suptitle('Histograms for All Variables', fontsize=16, fontweight='bold')
    
    # Flatten axes for easier iteration
    axes = axes.flatten()
    
    for i, col in enumerate(numeric_cols):
        if i < len(axes):
            axes[i].hist(data[col], bins=15, alpha=0.7, color='skyblue', edgecolor='black')
            axes[i].set_title(f'{col} Distribution')
            axes[i].set_xlabel(col)
            axes[i].set_ylabel('Frequency')
            axes[i].grid(True, alpha=0.3)
    
    # Hide unused subplots
    for i in range(len(numeric_cols), len(axes)):
        axes[i].set_visible(False)
    
    plt.tight_layout()
    plt.savefig('task6_histograms.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✓ Histograms saved as 'task6_histograms.png'")

def create_box_plot(data):
    """
    Task 7: Create box plot for disp vs hp
    """
    plt.figure(figsize=(12, 6))
    
    # Create subplots for both variables
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Box plot for disp
    ax1.boxplot(data['disp'], patch_artist=True, boxprops=dict(facecolor='lightblue'))
    ax1.set_title('Distribution of Displacement (disp)')
    ax1.set_ylabel('Displacement')
    ax1.grid(True, alpha=0.3)
    
    # Box plot for hp
    ax2.boxplot(data['hp'], patch_artist=True, boxprops=dict(facecolor='lightgreen'))
    ax2.set_title('Distribution of Horsepower (hp)')
    ax2.set_ylabel('Horsepower')
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('task7_boxplot.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✓ Box plots saved as 'task7_boxplot.png'")

def create_pair_plot(data):
    """
    Task 8: Create pair plot using seaborn
    """
    # Select numeric columns for pair plot
    numeric_data = data.select_dtypes(include=[np.number])
    
    # Create pair plot
    pair_plot = sns.pairplot(numeric_data, diag_kind='hist', 
                            plot_kws={'alpha': 0.6, 's': 20},
                            diag_kws={'bins': 15})
    
    pair_plot.fig.suptitle('Pair Plot of Numeric Variables', y=1.02, fontsize=16, fontweight='bold')
    pair_plot.fig.subplots_adjust(top=0.95)
    
    plt.savefig('task8_pairplot.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✓ Pair plot saved as 'task8_pairplot.png'")

def create_brand_histogram(data):
    """
    Task 16: Create histogram for cars per brand
    """
    # Extract brand names from the first column (car names)
    car_names = data.iloc[:, 0]  # First column contains car names
    brands = []
    
    for car_name in car_names:
        # Extract brand name (first word before space)
        brand = car_name.split()[0]
        brands.append(brand)
    
    # Count brands
    brand_counts = pd.Series(brands).value_counts()
    
    # Create histogram
    plt.figure(figsize=(12, 8))
    bars = plt.bar(brand_counts.index, brand_counts.values, 
                   color='coral', alpha=0.7, edgecolor='black')
    
    plt.title('Number of Cars per Brand', fontsize=16, fontweight='bold')
    plt.xlabel('Brand', fontsize=12)
    plt.ylabel('Number of Cars', fontsize=12)
    plt.xticks(rotation=45, ha='right')
    plt.grid(True, alpha=0.3, axis='y')
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                f'{int(height)}', ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig('task16_brand_histogram.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✓ Brand histogram saved as 'task16_brand_histogram.png'")
    print(f"\nBrand distribution:")
    print(brand_counts)

if __name__ == "__main__":
    main() 