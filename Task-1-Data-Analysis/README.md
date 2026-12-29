
# Student Performance Data Analysis

## 1. Project Overview

This project performs data analysis on a Student Performance Dataset using Python.

The main objective is to analyze student performance based on study hours, attendance, previous marks, and final marks.

## 2. Technologies Used

- Python 3.13
- Pandas
- Matplotlib
- Seaborn

## 3. Project Structure

Python_Data_Analysis/
- dataset/
  - student_performance.csv
- output/
  - bar_chart.png
  - scatter_plot.png
  - heatmap.png
- main.py
- requirements.txt
- README.md

## 4. Dataset Description

The dataset contains 20 student records and 5 columns.

- Student_ID: Unique student identifier.
- Study_Hours: Daily study hours.
- Attendance: Attendance percentage.
- Previous_Marks: Previous examination marks.
- Final_Marks: Final examination marks.

## 5. Data Analysis

The project performs:

- CSV data loading using Pandas.
- Missing value detection.
- Duplicate record detection.
- Mean and Median calculation.
- Maximum and Minimum calculation.
- Statistical summary using describe().

## 6. Data Visualization

Three visualizations are generated:

1. Bar Chart - Displays student final marks.
2. Scatter Plot - Shows the relationship between study hours and final marks.
3. Heatmap - Displays correlation between numerical variables.

## 7. Key Findings

- Average Final Marks: 69
- Average Study Hours: 5.45
- Average Attendance: 81.50%
- Highest Final Marks: 95
- Lowest Final Marks: 45
- Top Performing Student: S020
- Study Hours and Final Marks Correlation: 0.99

## 8. Conclusion

The analysis indicates a strong positive relationship between study hours and final marks in this sample dataset.

Pandas was used for data analysis, while Matplotlib and Seaborn were used for visualization.

## 9. How to Run

1. Install the required libraries.
2. Place the CSV file inside the dataset folder.
3. Run the following command:

python main.py

## 10. Output

The generated charts are saved in the output folder.
