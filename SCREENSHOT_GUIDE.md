# CYB810 Lab Activity - Screenshot Guide

## 📸 Screenshot Requirements for Each Task

This guide provides the exact outputs you need to screenshot for each task in your assignment.

---

## Task 1-2: Import Libraries and Load Dataset

**File**: `task1-2_import_loading.txt`

**Expected Output**:

```
============================================================
CYB810: Analytics for Security and Privacy
Lab Activity - Week 4 - Data Analytics
============================================================

Task 2: Loading the dataset...
✓ Dataset loaded successfully!
Dataset shape: (32, 12)
```

**Screenshot Instructions**:

1. Run the script: `python3 cyb810_lab_activity_week4.py`
2. Take screenshot when you see this output
3. Include the terminal prompt showing the command

---

## Task 3: Display Head of Dataset

**File**: `task3_head_output.txt`

**Expected Output**:

```
==================================================
Task 3: Display the head of the dataset
==================================================
          Unnamed: 0   mpg  cyl   disp   hp  drat     wt   qsec  vs  am  gear  carb
0          Mazda RX4  21.0    6  160.0  110  3.90  2.620  16.46   0   1     4     4
1      Mazda RX4 Wag  21.0    6  160.0  110  3.90  2.875  17.02   0   1     4     4
2         Datsun 710  22.8    4  108.0   93  3.85  2.320  18.61   1   1     4     1
3     Hornet 4 Drive  21.4    6  258.0  110  3.08  3.215  19.44   1   0     3     1
4  Hornet Sportabout  18.7    8  360.0  175  3.15  3.440  17.02   0   0     3     2
```

**Screenshot Instructions**:

1. Continue running the script
2. Take screenshot when this output appears
3. Ensure all 5 rows are visible

---

## Task 4: Display Tail of Dataset

**File**: `task4_tail_output.txt`

**Expected Output**:

```
==================================================
Task 4: Display the bottom 5 rows of the dataset
==================================================
        Unnamed: 0   mpg  cyl   disp   hp  drat     wt  qsec  vs  am  gear  carb
27    Lotus Europa  30.4    4   95.1  113  3.77  1.513  16.9   1   1     5     2
28  Ford Pantera L  15.8    8  351.0  264  4.22  3.170  14.5   0   1     5     4
29    Ferrari Dino  19.7    6  145.0  175  3.62  2.770  15.5   0   1     5     6
30   Maserati Bora  15.0    8  301.0  335  3.54  3.570  14.6   0   1     5     8
31      Volvo 142E  21.4    4  121.0  109  4.11  2.780  18.6   1   1     4     2
```

**Screenshot Instructions**:

1. Continue running the script
2. Take screenshot when this output appears
3. Ensure all 5 rows are visible

---

## Task 5: Summary Statistics

**File**: `task5_describe_output.txt`

**Expected Output**:

```
==================================================
Task 5: Summary statistics of the dataset
==================================================
             mpg        cyl        disp          hp  ...         vs         am       gear     carb
count  32.000000  32.000000   32.000000   32.000000  ...  32.000000  32.000000  32.000000  32.0000
mean   20.090625   6.187500  230.721875  146.687500  ...   0.437500   0.406250   3.687500   2.8125
std     6.026948   1.785922  123.938694   68.562868  ...   0.504016   0.498991   0.737804   1.6152
min    10.400000   4.000000   71.100000   52.000000  ...   0.000000   0.000000   3.000000   1.0000
25%    15.425000   4.000000  120.825000   96.500000  ...   0.000000   0.000000   3.000000   2.0000
50%    19.200000   6.000000  196.300000  123.000000  ...   0.000000   0.000000   4.000000   2.0000
75%    22.800000   8.000000  326.000000  180.000000  ...   1.000000   1.000000   4.000000   4.0000
max    33.900000   8.000000  472.000000  335.000000  ...   1.000000   1.000000   5.000000   8.0000

[8 rows x 11 columns]
```

**Screenshot Instructions**:

1. Continue running the script
2. Take screenshot when this output appears
3. Ensure all statistics are visible

---

## Task 6: Histograms for All Variables

**File**: `task6_histograms_output.txt`

**Expected Output**:

```
==================================================
Task 6: Creating histograms for all variables
==================================================
✓ Histograms saved as 'task6_histograms.png'
```

**Screenshot Instructions**:

1. Continue running the script
2. Take screenshot of the terminal output
3. **ALSO** take screenshot of the histogram plot window when it appears
4. Save the plot screenshot as `task6_histograms_screenshot.png`

---

## Task 7: Box Plot for disp vs hp

**File**: `task7_boxplot_output.txt`

**Expected Output**:

```
==================================================
Task 7: Creating box plot for disp vs hp
==================================================
✓ Box plots saved as 'task7_boxplot.png'
```

**Screenshot Instructions**:

1. Continue running the script
2. Take screenshot of the terminal output
3. **ALSO** take screenshot of the box plot window when it appears
4. Save the plot screenshot as `task7_boxplot_screenshot.png`

---

## Task 8: Pair Plot using Seaborn

**File**: `task8_pairplot_output.txt`

**Expected Output**:

```
==================================================
Task 8: Creating pair plot using seaborn
==================================================
✓ Pair plot saved as 'task8_pairplot.png'
```

**Screenshot Instructions**:

1. Continue running the script
2. Take screenshot of the terminal output
3. **ALSO** take screenshot of the pair plot window when it appears
4. Save the plot screenshot as `task8_pairplot_screenshot.png`

---

## Task 9: Count Duplicate Rows

**File**: `task9_duplicate_count.txt`

**Expected Output**:

```
==================================================
Task 9: Checking for duplicate rows
==================================================
Total number of duplicate rows: 0
```

**Screenshot Instructions**:

1. Continue running the script
2. Take screenshot when this output appears

---

## Task 12: Remove Duplicate Rows

**File**: `task12_duplicate_removal.txt`

**Expected Output**:

```
==================================================
Task 12: Removing duplicate rows
==================================================
Rows before removing duplicates: 32
Rows after removing duplicates: 32
Duplicates removed: 0
```

**Screenshot Instructions**:

1. Continue running the script
2. Take screenshot when this output appears

---

## Task 13: Drop Missing Values

**File**: `task13_missing_values.txt`

**Expected Output**:

```
==================================================
Task 13: Dropping missing values
==================================================
Rows before dropping missing values: 32
Rows after dropping missing values: 32
Rows with missing values removed: 0
```

**Screenshot Instructions**:

1. Continue running the script
2. Take screenshot when this output appears

---

## Task 14: Find Null Values

**File**: `task14_null_values.txt`

**Expected Output**:

```
==================================================
Task 14: Finding null values
==================================================
Null values in each column:
Unnamed: 0    0
mpg           0
cyl           0
disp          0
hp            0
drat          0
wt            0
qsec          0
vs            0
am            0
gear          0
carb          0
dtype: int64
```

**Screenshot Instructions**:

1. Continue running the script
2. Take screenshot when this output appears
3. Ensure all columns are visible

---

## Task 15: Drop Missing Values (Redundant)

**File**: `task15_final_shape.txt`

**Expected Output**:

```
==================================================
Task 15: Dropping missing values (redundant)
==================================================
Final dataset shape after cleaning: (32, 12)
```

**Screenshot Instructions**:

1. Continue running the script
2. Take screenshot when this output appears

---

## Task 16: Brand Histogram

**File**: `task16_brand_histogram.txt`

**Expected Output**:

```
==================================================
Task 16: Creating histogram for cars per brand
==================================================
✓ Brand histogram saved as 'task16_brand_histogram.png'

Brand distribution:
Merc        7
Mazda       2
Fiat        2
Toyota      2
Hornet      2
Duster      1
Camaro      1
Maserati    1
Ferrari     1
Ford        1
Lotus       1
Porsche     1
Pontiac     1
AMC         1
Valiant     1
Dodge       1
Datsun      1
Honda       1
Chrysler    1
Lincoln     1
Cadillac    1
Volvo       1
Name: count, dtype: int64
```

**Screenshot Instructions**:

1. Continue running the script
2. Take screenshot of the terminal output
3. **ALSO** take screenshot of the brand histogram window when it appears
4. Save the plot screenshot as `task16_brand_histogram_screenshot.png`

---

## 📋 Complete Screenshot Checklist

### Terminal Output Screenshots:

- [ ] Task 1-2: Import and data loading
- [ ] Task 3: Head of dataset
- [ ] Task 4: Tail of dataset
- [ ] Task 5: Summary statistics
- [ ] Task 6: Histograms terminal output
- [ ] Task 7: Box plot terminal output
- [ ] Task 8: Pair plot terminal output
- [ ] Task 9: Duplicate count
- [ ] Task 12: Duplicate removal
- [ ] Task 13: Missing value removal
- [ ] Task 14: Null values
- [ ] Task 15: Final dataset shape
- [ ] Task 16: Brand histogram terminal output

### Plot Window Screenshots:

- [ ] Task 6: Histograms plot window
- [ ] Task 7: Box plot window
- [ ] Task 8: Pair plot window
- [ ] Task 16: Brand histogram window

### Generated Files:

- [ ] task6_histograms.png
- [ ] task7_boxplot.png
- [ ] task8_pairplot.png
- [ ] task16_brand_histogram.png

---

## 🎯 How to Take Screenshots

### For Terminal Outputs:

1. **Full-screen capture** of the terminal window
2. **Include the command prompt** showing the execution
3. **Ensure all text is readable**
4. **Save with descriptive names** (e.g., "task3_head_screenshot.png")

### For Plot Windows:

1. **Capture the entire plot window**
2. **Ensure the plot is fully visible**
3. **Include the plot title and axes**
4. **Save with descriptive names** (e.g., "task6_histograms_window.png")

---

## 📁 Final Submission Structure

```
Assignment_Submission/
├── CYB810_Lab_Activity_Week4_Assignment.pdf
├── cyb810_lab_activity_week4.py
├── cars.csv
├── requirements.txt
├── Screenshots/
│   ├── task1-2_import_loading.png
│   ├── task3_head_output.png
│   ├── task4_tail_output.png
│   ├── task5_describe_output.png
│   ├── task6_histograms_terminal.png
│   ├── task6_histograms_window.png
│   ├── task7_boxplot_terminal.png
│   ├── task7_boxplot_window.png
│   ├── task8_pairplot_terminal.png
│   ├── task8_pairplot_window.png
│   ├── task9_duplicate_count.png
│   ├── task12_duplicate_removal.png
│   ├── task13_missing_values.png
│   ├── task14_null_values.png
│   ├── task15_final_shape.png
│   ├── task16_brand_histogram_terminal.png
│   └── task16_brand_histogram_window.png
└── Generated_Plots/
    ├── task6_histograms.png
    ├── task7_boxplot.png
    ├── task8_pairplot.png
    └── task16_brand_histogram.png
```

---

## 🚀 Quick Start

1. **Run the script**: `python3 cyb810_lab_activity_week4.py`
2. **Take screenshots** as each output appears
3. **Capture plot windows** when they open
4. **Save all screenshots** with descriptive names
5. **Organize files** according to the structure above

**Your assignment is ready for screenshot capture!** 📸
