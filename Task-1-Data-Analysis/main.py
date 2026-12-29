
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

DATASET_PATH = "dataset/student_performance.csv"
OUTPUT_FOLDER = "output"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

print("=" * 55)
print("       STUDENT PERFORMANCE DATA ANALYSIS")
print("=" * 55)


# ==========================================
# 2. LOAD DATASET
# ==========================================

df = pd.read_csv(DATASET_PATH)

print("\n1. DATASET PREVIEW")
print(df.head().to_string(index=False))

print("\n2. DATASET INFORMATION")
df.info()

print("\n3. DATASET SHAPE")
print(f"Total Rows: {df.shape[0]}")
print(f"Total Columns: {df.shape[1]}")


# ==========================================
# 3. DATA CLEANING
# ==========================================

print("\n4. DATA CLEANING")

print("Missing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:", df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

print("Records after cleaning:", len(df))


# ==========================================
# 4. STATISTICAL ANALYSIS
# ==========================================

print("\n5. STATISTICAL ANALYSIS")

numeric_df = df.select_dtypes(include="number")

print("\nAverage Values:")
print(numeric_df.mean())

print("\nMedian Values:")
print(numeric_df.median())

print("\nMaximum Values:")
print(numeric_df.max())

print("\nMinimum Values:")
print(numeric_df.min())

print("\nFinal Marks Average:")
print(df["Final_Marks"].mean())

print("\nTotal Final Marks:")
print(df["Final_Marks"].sum())

print("\nComplete Statistical Summary:")
print(numeric_df.describe())


# ==========================================
# 5. BAR CHART
# ==========================================

print("\n6. GENERATING BAR CHART")

plt.figure(figsize=(12, 6))

plt.bar(
    df["Student_ID"],
    df["Final_Marks"]
)

plt.title("Student Final Marks Analysis")
plt.xlabel("Student ID")
plt.ylabel("Final Marks")

plt.xticks(rotation=45)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_FOLDER, "bar_chart.png"),
    dpi=300
)

plt.close()


# ==========================================
# 6. SCATTER PLOT
# ==========================================

print("GENERATING SCATTER PLOT")

plt.figure(figsize=(10, 6))

plt.scatter(
    df["Study_Hours"],
    df["Final_Marks"],
    alpha=0.8
)

plt.title("Study Hours vs Final Marks")
plt.xlabel("Study Hours")
plt.ylabel("Final Marks")

plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_FOLDER, "scatter_plot.png"),
    dpi=300
)

plt.close()


# ==========================================
# 7. HEATMAP
# ==========================================

print("GENERATING HEATMAP")

correlation = numeric_df.corr()

plt.figure(figsize=(10, 7))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Student Performance Correlation Heatmap")
plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_FOLDER, "heatmap.png"),
    dpi=300
)

plt.close()


# ==========================================
# 8. DATA INSIGHTS AND OBSERVATIONS
# ==========================================

print("\n7. DATA INSIGHTS AND OBSERVATIONS")

average_marks = df["Final_Marks"].mean()
average_study = df["Study_Hours"].mean()
average_attendance = df["Attendance"].mean()

highest_marks = df["Final_Marks"].max()
lowest_marks = df["Final_Marks"].min()

top_student = df.loc[
    df["Final_Marks"].idxmax()
]

print(f"1. Average Final Marks: {average_marks:.2f}")

print(f"2. Average Study Hours: {average_study:.2f}")

print(f"3. Average Attendance: {average_attendance:.2f}%")

print(f"4. Highest Final Marks: {highest_marks}")

print(f"5. Lowest Final Marks: {lowest_marks}")

print(
    f"6. Top Performing Student: "
    f"{top_student['Student_ID']} "
    f"with {top_student['Final_Marks']} marks"
)

print(
    "\n7. Correlation between Study Hours "
    "and Final Marks:"
)

print(
    round(
        df["Study_Hours"].corr(df["Final_Marks"]),
        2
    )
)


# ==========================================
# 9. FINAL REPORT
# ==========================================

print("\n" + "=" * 55)
print("             ANALYSIS COMPLETED")
print("=" * 55)

print("\nGenerated Visualization Files:")

print("- output/bar_chart.png")
print("- output/scatter_plot.png")
print("- output/heatmap.png")

print("\nAll analysis tasks completed successfully!")
