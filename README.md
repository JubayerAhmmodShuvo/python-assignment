# CYB810: Analytics for Security and Privacy

## Lab Activity - Week 4: Data Analytics Using Python Libraries

### Overview

This lab activity focuses on data analytics using Python libraries including Pandas, NumPy, Matplotlib, and Seaborn. The analysis is performed on a cars.csv dataset containing automobile specifications and performance metrics.

### Dataset Information

The `cars.csv` file contains the classic mtcars dataset with the following variables:

- **Car Name**: Name of the automobile
- **mpg**: Miles per gallon (fuel efficiency)
- **cyl**: Number of cylinders
- **disp**: Engine displacement (cubic inches)
- **hp**: Horsepower
- **drat**: Rear axle ratio
- **wt**: Weight (1000 lbs)
- **qsec**: Quarter mile time
- **vs**: V/S (V engine or straight engine)
- **am**: Transmission (0 = automatic, 1 = manual)
- **gear**: Number of forward gears
- **carb**: Number of carburetors

### Prerequisites

Before running this lab activity, ensure you have the following Python packages installed:

```bash
pip install pandas numpy matplotlib seaborn
```

### Files Included

1. `cyb810_lab_activity_week4.py` - Main Python script containing all tasks
2. `cars.csv` - Dataset file
3. `README.md` - This documentation file

### How to Run the Lab Activity

#### Method 1: Run the Complete Script

```bash
python cyb810_lab_activity_week4.py
```

#### Method 2: Run Individual Tasks

You can also run individual tasks by importing the functions:

```python
from cyb810_lab_activity_week4 import *

# Load the data
car = pd.read_csv("cars.csv")

# Run specific tasks
create_histograms(car)  # Task 6
create_box_plot(car)    # Task 7
create_pair_plot(car)   # Task 8
create_brand_histogram(car)  # Task 16
```

### Task-by-Task Breakdown

#### Task 1: Import Libraries

**Objective**: Import required Python libraries for data analysis

```python
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
sns.set(color_codes=True)
```

#### Task 2: Load Dataset

**Objective**: Load the cars.csv dataset using pandas

```python
car = pd.read_csv("cars.csv")
```

**Expected Output**: Dataset loaded with shape (32, 12)

#### Task 3: Display Head of Dataset

**Objective**: Show the first 5 rows of the dataset

```python
print(car.head())
```

**Expected Output**: First 5 rows showing car names and specifications

#### Task 4: Display Tail of Dataset

**Objective**: Show the last 5 rows of the dataset

```python
print(car.tail())
```

**Expected Output**: Last 5 rows showing car names and specifications

#### Task 5: Summary Statistics

**Objective**: Generate descriptive statistics for all numeric variables

```python
print(car.describe())
```

**Expected Output**: Statistical summary including count, mean, std, min, 25%, 50%, 75%, max for each numeric column

#### Task 6: Histograms for All Variables

**Objective**: Create histograms to visualize the distribution of all numeric variables
**Function**: `create_histograms(car)`
**Output**:

- Displays histograms for all numeric variables
- Saves plot as 'task6_histograms.png'
- Shows distribution patterns for mpg, cyl, disp, hp, drat, wt, qsec, vs, am, gear, carb

#### Task 7: Box Plot for disp vs hp

**Objective**: Create box plots to visualize the distribution of displacement and horsepower
**Function**: `create_box_plot(car)`
**Output**:

- Displays side-by-side box plots for disp and hp
- Saves plot as 'task7_boxplot.png'
- Shows median, quartiles, and outliers for both variables

#### Task 8: Pair Plot using Seaborn

**Objective**: Create a comprehensive pair plot showing relationships between all numeric variables
**Function**: `create_pair_plot(car)`
**Output**:

- Displays pair plot matrix for all numeric variables
- Saves plot as 'task8_pairplot.png'
- Shows scatter plots and histograms for variable relationships

#### Task 9: Count Duplicate Rows

**Objective**: Identify and count duplicate rows in the dataset

```python
duplicate_count = car.duplicated().sum()
print(f"Total number of duplicate rows: {duplicate_count}")
```

**Expected Output**: Number of duplicate rows (likely 0 for this clean dataset)

#### Task 12: Remove Duplicate Rows

**Objective**: Remove any duplicate rows from the dataset

```python
car_cleaned = car.drop_duplicates()
```

**Expected Output**: Dataset with duplicates removed (if any existed)

#### Task 13: Drop Missing Values

**Objective**: Remove rows with missing values

```python
car_no_missing = car_cleaned.dropna()
```

**Expected Output**: Dataset with missing values removed

#### Task 14: Find Null Values

**Objective**: Count null values in each column

```python
null_counts = car.isnull().sum()
print(null_counts)
```

**Expected Output**: Count of null values for each column (likely 0 for this clean dataset)

#### Task 15: Drop Missing Values (Redundant)

**Objective**: Remove missing values from the dataset

```python
car_final = car.dropna()
```

**Expected Output**: Final cleaned dataset

#### Task 16: Brand Histogram

**Objective**: Create a histogram showing the number of cars per brand
**Function**: `create_brand_histogram(car_final)`
**Output**:

- Displays bar chart of car counts by brand
- Saves plot as 'task16_brand_histogram.png'
- Shows brand distribution (e.g., Merc, Toyota, Ford, etc.)

### Expected Output Files

When you run the complete script, it will generate the following image files:

1. `task6_histograms.png` - Histograms for all variables
2. `task7_boxplot.png` - Box plots for disp and hp
3. `task8_pairplot.png` - Pair plot matrix
4. `task16_brand_histogram.png` - Brand distribution histogram

### Key Insights from the Analysis

#### Data Overview

- **Dataset Size**: 32 cars with 12 variables each
- **Data Quality**: Clean dataset with no missing values or duplicates
- **Variable Types**: Mix of continuous (mpg, disp, hp) and categorical (cyl, vs, am) variables

#### Key Findings

1. **Fuel Efficiency**: MPG ranges from ~10 to ~34, showing wide variation
2. **Engine Types**: Mix of 4, 6, and 8 cylinder engines
3. **Performance**: Horsepower ranges from ~50 to ~335
4. **Brand Distribution**: Mercedes (Merc) has the most models in the dataset
5. **Transmission**: Mix of automatic and manual transmissions

#### Visualization Insights

- **Histograms**: Show distribution patterns for each variable
- **Box Plots**: Reveal outliers and distribution shapes for disp and hp
- **Pair Plot**: Shows correlations between variables
- **Brand Chart**: Visualizes manufacturer representation in the dataset

### Troubleshooting

#### Common Issues and Solutions

1. **File Not Found Error**

   - Ensure `cars.csv` is in the same directory as the Python script
   - Check file permissions

2. **Import Errors**

   - Install required packages: `pip install pandas numpy matplotlib seaborn`
   - Check Python version compatibility

3. **Display Issues**

   - For headless environments, add `plt.switch_backend('Agg')` before plotting
   - Ensure matplotlib backend is properly configured

4. **Memory Issues**
   - For large datasets, consider processing in chunks
   - Close plots after saving to free memory

### Academic Integrity

This lab activity is designed for educational purposes. When submitting your work:

- Include all generated plots and outputs
- Document any modifications made to the code
- Provide clear explanations of your findings
- Cite any external resources used

### Additional Resources

- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Tutorial](https://matplotlib.org/stable/tutorials/index.html)
- [Seaborn Documentation](https://seaborn.pydata.org/)
- [NumPy Documentation](https://numpy.org/doc/)

### Contact Information

For questions about this lab activity, contact your instructor or refer to the course materials.
# python-assignment
