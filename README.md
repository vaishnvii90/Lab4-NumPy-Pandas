# Lab 4 – NumPy and Pandas Programs

**Course:** B.Tech CSE  
**Lab:** 4 – NumPy and Pandas  
**Language:** Python

## Introduction

This repository contains three Python programs demonstrating the use of NumPy and Pandas for array operations, data filtering, sorting, and missing-value handling.

## Question 1: FPL19 – NumPy Array Analyzer

### Description
This program creates a NumPy array from user input and performs the following operations:

- Displays the maximum and minimum values.
- Calculates the mean of the array.
- Extracts elements at indices 1, 3, 5, etc., using slicing.
- Adds 5 to every element using vectorized operations.
- Displays the mean up to two decimal places.

### Sample 1

**Input**
```text
5
10 20 30 40 50
```

**Output**
```text
Maximum: 50
Minimum: 10
Mean: 30.00
Elements at indices 1, 3, 5, ...: [20 40]
Array after adding 5: [15 25 35 45 55]
```

### Sample 2

**Input**
```text
4
-5 0 5 10
```

**Output**
```text
Maximum: 10
Minimum: -5
Mean: 2.50
Elements at indices 1, 3, 5, ...: [ 0 10]
Array after adding 5: [ 0  5 10 15]
```

### Sample 3

**Input**
```text
6
2 4 6 8 10 12
```

**Output**
```text
Maximum: 12
Minimum: 2
Mean: 7.00
Elements at indices 1, 3, 5, ...: [ 4  8 12]
Array after adding 5: [ 7  9 11 13 15 17]
```

---

## Question 2: FPL20 – Pandas Filtering and Sorting

### Description
This program reads student records and creates a Pandas DataFrame.

A student is eligible if:
- Marks are at least 60.
- Attendance is at least 75%.

The program filters eligible students, sorts them by marks in descending order, and sorts names alphabetically when marks are equal. It also displays the total number of eligible students.

### Sample 1 – Eligible Students

**Input**
```text
4
Asha 85 90
Ravi 55 80
Meera 92 95
Karan 70 78
```

**Output**
```text
Eligible Students:
    name  marks  attendance
2  Meera     92          95
0   Asha     85          90
3  Karan     70          78

Total Eligible Students: 3
```

### Sample 2 – No Eligible Students

**Input**
```text
3
A 40 90
B 55 60
C 50 70
```

**Output**
```text
No Eligible Students
Total Eligible Students: 0
```

### Sample 3 – Tied Marks

**Input**
```text
4
Riya 80 90
Aman 80 85
Zoya 90 95
Karan 80 80
```

**Output**
```text
Eligible Students:
    name  marks  attendance
2   Zoya     90          95
0   Aman     80          85
3  Karan     80          80
1   Riya     80          90

Total Eligible Students: 4
```

---

## Question 3: FPL21 – Missing-Value Cleaning and Group Summary

### Description
This program uses Pandas to handle missing values in category-value records.

The program:
- Converts values into numeric data.
- Identifies missing values represented by NA.
- Replaces missing values with the mean of their respective category.
- Counts the number of missing values filled.
- Calculates the final average for each category.
- Sorts category names alphabetically.
- Saves the cleaned records in `cleaned_data.csv`.

### Sample 1 – Missing Values

**Input**
```text
4
A 10
A NA
B 20
B 40
```

**Output**
```text
Missing Values Filled: 1
Category A Average: 10.00
Category B Average: 30.00
```

### Sample 2 – Multiple Missing Values

**Input**
```text
4
X 5
X 15
Y 30
Y NA
```

**Output**
```text
Missing Values Filled: 1
Category X Average: 10.00
Category Y Average: 30.00
```

### Sample 3 – No Missing Values

**Input**
```text
4
C 10
A 20
C 30
A 40
```

**Output**
```text
Missing Values Filled: 0
Category A Average: 30.00
Category C Average: 20.00
```

### Generated File

The cleaned records are saved automatically in:

`Question3_MissingValues/cleaned_data.csv`

---


## Conclusion

This lab demonstrates practical applications of NumPy and Pandas in Python, including numerical operations, data analysis, filtering, sorting, missing-value treatment, and CSV file handling.
