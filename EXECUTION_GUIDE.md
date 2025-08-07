# CYB810 Lab Activity - Step-by-Step Execution Guide

## Quick Start

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Run the Complete Lab Activity

```bash
python cyb810_lab_activity_week4.py
```

## Detailed Step-by-Step Execution

### Prerequisites Check

Before running the lab activity, ensure you have:

- Python 3.7 or higher installed
- All required packages installed
- The `cars.csv` file in the same directory

### Step 1: Environment Setup

```bash
# Check Python version
python --version

# Install required packages
pip install pandas numpy matplotlib seaborn

# Verify installation
python -c "import pandas, numpy, matplotlib, seaborn; print('All packages installed successfully!')"
```

### Step 2: Verify Dataset

```bash
# Check if cars.csv exists
ls -la cars.csv

# Quick verification of dataset structure
python -c "import pandas as pd; df = pd.read_csv('cars.csv'); print(f'Dataset shape: {df.shape}'); print('Columns:', list(df.columns))"
```

### Step 3: Run Individual Tasks

#### Task 1-2: Import Libraries and Load Data

```python
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
sns.set(color_codes=True)

# Load the dataset
car = pd.read_csv("cars.csv")
print(f"Dataset loaded successfully! Shape: {car.shape}")
```

**Expected Output:**

```
Dataset loaded successfully! Shape: (32, 12)
```

#### Task 3: Display Head

```python
print(car.head())
```

**Expected Output:**

```
                    mpg  cyl   disp   hp  drat     wt   qsec  vs  am  gear  carb
Mazda RX4           21.0    6  160.0  110  3.90  2.620  16.46   0   1     4     4
Mazda RX4 Wag       21.0    6  160.0  110  3.90  2.875  17.02   0   1     4     4
Datsun 710          22.8    4  108.0   93  3.85  2.320  18.61   1   1     4     1
Hornet 4 Drive      21.4    6  258.0  110  3.08  3.215  19.44   1   0     3     1
Hornet Sportabout   18.7    8  360.0  175  3.15  3.440  17.02   0   0     3     2
```

#### Task 4: Display Tail

```python
print(car.tail())
```

**Expected Output:**

```
                    mpg  cyl   disp   hp  drat     wt   qsec  vs  am  gear  carb
Porsche 914-2       26.0    4  120.3   91  4.43  2.140  16.70   0   1     5     2
Lotus Europa        30.4    4   95.1  113  3.77  1.513  16.90   1   1     5     2
Ford Pantera L      15.8    8  351.0  264  4.22  3.170  14.50   0   1     5     4
Ferrari Dino        19.7    6  145.0  175  3.62  2.770  15.50   0   1     5     6
Maserati Bora       15.0    8  301.0  335  3.54  3.570  14.60   0   1     5     8
```

#### Task 5: Summary Statistics

```python
print(car.describe())
```

**Expected Output:**

```
              mpg        cyl        disp          hp        drat         wt        qsec         vs          am       gear       carb
count  32.000000  32.000000   32.000000   32.000000  32.000000  32.000000  32.000000  32.000000  32.000000  32.000000  32.000000
mean   20.090625   6.187500  230.721875  146.687500   3.596563   3.217250  17.848750   0.437500   0.406250   3.687500   2.812500
std     6.026948   1.785922  123.938694   68.562868   0.534679   0.978457   1.786943   0.504016   0.498991   0.737804   1.615200
min    10.400000   4.000000   71.100000   52.000000   2.760000   1.513000  14.500000   0.000000   0.000000   3.000000   1.000000
25%    15.425000   4.000000  120.825000   96.500000   3.080000   2.581250  16.892500   0.000000   0.000000   3.000000   2.000000
50%    19.200000   6.000000  196.300000  123.000000   3.695000   3.325000  17.710000   0.000000   0.000000   4.000000   2.000000
75%    22.800000   8.000000  326.000000  180.000000   3.920000   3.610000  18.560000   1.000000   1.000000   4.000000   4.000000
max    33.900000   8.000000  472.000000  335.000000   4.930000   5.424000  22.900000   1.000000   1.000000   5.000000   8.000000
```

#### Task 6: Histograms for All Variables

```python
# Run the function
create_histograms(car)
```

**Expected Output:**

- Displays histograms for all numeric variables
- Saves plot as 'task6_histograms.png'
- Shows distribution patterns for each variable

#### Task 7: Box Plot for disp vs hp

```python
# Run the function
create_box_plot(car)
```

**Expected Output:**

- Displays side-by-side box plots for disp and hp
- Saves plot as 'task7_boxplot.png'
- Shows median, quartiles, and outliers

#### Task 8: Pair Plot using Seaborn

```python
# Run the function
create_pair_plot(car)
```

**Expected Output:**

- Displays pair plot matrix for all numeric variables
- Saves plot as 'task8_pairplot.png'
- Shows scatter plots and histograms for variable relationships

#### Task 9: Count Duplicate Rows

```python
duplicate_count = car.duplicated().sum()
print(f"Total number of duplicate rows: {duplicate_count}")
```

**Expected Output:**

```
Total number of duplicate rows: 0
```

#### Task 12: Remove Duplicate Rows

```python
car_cleaned = car.drop_duplicates()
print(f"Rows before removing duplicates: {len(car)}")
print(f"Rows after removing duplicates: {len(car_cleaned)}")
print(f"Duplicates removed: {len(car) - len(car_cleaned)}")
```

**Expected Output:**

```
Rows before removing duplicates: 32
Rows after removing duplicates: 32
Duplicates removed: 0
```

#### Task 13: Drop Missing Values

```python
car_no_missing = car_cleaned.dropna()
print(f"Rows before dropping missing values: {len(car_cleaned)}")
print(f"Rows after dropping missing values: {len(car_no_missing)}")
print(f"Rows with missing values removed: {len(car_cleaned) - len(car_no_missing)}")
```

**Expected Output:**

```
Rows before dropping missing values: 32
Rows after dropping missing values: 32
Rows with missing values removed: 0
```

#### Task 14: Find Null Values

```python
null_counts = car.isnull().sum()
print("Null values in each column:")
print(null_counts)
```

**Expected Output:**

```
Null values in each column:
     0
mpg  0
cyl  0
disp 0
hp   0
drat 0
wt   0
qsec 0
vs   0
am   0
gear 0
carb 0
dtype: int64
```

#### Task 15: Drop Missing Values (Redundant)

```python
car_final = car.dropna()
print(f"Final dataset shape after cleaning: {car_final.shape}")
```

**Expected Output:**

```
Final dataset shape after cleaning: (32, 12)
```

#### Task 16: Brand Histogram

```python
# Run the function
create_brand_histogram(car_final)
```

**Expected Output:**

- Displays bar chart of car counts by brand
- Saves plot as 'task16_brand_histogram.png'
- Shows brand distribution with counts

## Screenshot Instructions

### For Each Task, Take Screenshots of:

1. **Task 1-2**: Terminal showing successful import and data loading
2. **Task 3**: Output of `car.head()` command
3. **Task 4**: Output of `car.tail()` command
4. **Task 5**: Output of `car.describe()` command
5. **Task 6**: Generated histogram plot window
6. **Task 7**: Generated box plot window
7. **Task 8**: Generated pair plot window
8. **Task 9**: Output showing duplicate count
9. **Task 12**: Output showing duplicate removal
10. **Task 13**: Output showing missing value removal
11. **Task 14**: Output showing null value counts
12. **Task 15**: Output showing final dataset shape
13. **Task 16**: Generated brand histogram plot window

### Screenshot Tips:

- Use full-screen captures when possible
- Include the terminal/console window showing the command
- For plots, capture the entire plot window
- Save screenshots with descriptive names (e.g., "task3_head_output.png")

## Troubleshooting Common Issues

### Issue 1: Import Errors

```bash
# Solution: Install missing packages
pip install pandas numpy matplotlib seaborn
```

### Issue 2: File Not Found

```bash
# Solution: Check file location
ls -la cars.csv
# If not found, ensure you're in the correct directory
pwd
```

### Issue 3: Display Issues

```python
# Add this at the beginning of your script for headless environments
import matplotlib
matplotlib.use('Agg')
```

### Issue 4: Memory Issues

```python
# Close plots after saving to free memory
plt.close('all')
```

## Verification Checklist

After running the complete script, verify you have:

- [ ] All 4 PNG files generated:
  - [ ] task6_histograms.png
  - [ ] task7_boxplot.png
  - [ ] task8_pairplot.png
  - [ ] task16_brand_histogram.png
- [ ] Terminal output showing all tasks completed successfully
- [ ] No error messages in the output
- [ ] Dataset shape confirmed as (32, 12)
- [ ] All statistical outputs displayed correctly

## Submission Checklist

Before submitting your assignment, ensure you have:

- [ ] All Python code files
- [ ] All generated plot images
- [ ] Screenshots of terminal outputs
- [ ] README.md file with documentation
- [ ] requirements.txt file
- [ ] cars.csv dataset file
- [ ] Clear explanations of findings and insights
