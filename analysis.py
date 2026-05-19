import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Create output folder if not exists
if not os.path.exists("output"):
    os.makedirs("output")

# Load dataset
df = pd.read_csv("data/dataset.csv")

print("✅ Data Loaded Successfully")
print(df.head())

# Data Cleaning
df = df.dropna()
df = df.drop_duplicates()

print("✅ Data Cleaned")
print("Shape:", df.shape)

# ===== VISUALIZATIONS =====

# 1. Marks Distribution
sns.histplot(df['marks'])
plt.title("Marks Distribution")
plt.savefig("output/marks_distribution.png")
plt.clf()

# 2. Study vs Marks
sns.scatterplot(x='hours_studied', y='marks', data=df)
plt.title("Hours Studied vs Marks")
plt.savefig("output/study_vs_marks.png")
plt.clf()

# 3. Attendance Distribution
sns.histplot(df['attendance'])
plt.title("Attendance Distribution")
plt.savefig("output/attendance_distribution.png")
plt.clf()

# 4. Correlation Heatmap
sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.title("Correlation Heatmap")
plt.savefig("output/correlation_heatmap.png")
plt.clf()

# 5. Boxplot
sns.boxplot(x=df['marks'])
plt.title("Marks Boxplot")
plt.savefig("output/boxplot.png")
plt.clf()

# 6. Pairplot
sns.pairplot(df)
plt.savefig("output/pairplot.png")
plt.close()

print("✅ All graphs saved in output folder")

