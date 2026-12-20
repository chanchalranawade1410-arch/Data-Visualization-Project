
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create folder to save charts
os.makedirs("charts", exist_ok=True)

# Load Dataset
df = pd.read_csv("StudentsPerformance.csv")

# Dataset Information
print("========== DATASET INFORMATION ==========")

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())


# Custom Theme and Color Palette
sns.set_theme(style="whitegrid", palette="viridis")


# 1. BAR CHART
plt.figure(figsize=(8, 5))

avg_scores = df[
    ["math score", "reading score", "writing score"]
].mean()

sns.barplot(x=avg_scores.index, y=avg_scores.values)

plt.title("Average Scores Across Three Subjects")
plt.xlabel("Subjects")
plt.ylabel("Average Score")
plt.ylim(0, 100)

plt.tight_layout()
plt.savefig("charts/bar_chart.png")
plt.close()


# 2. HISTOGRAM
plt.figure(figsize=(8, 5))

sns.histplot(
    df["math score"],
    bins=10,
    kde=True,
    color="teal"
)

plt.title("Distribution of Mathematics Scores")
plt.xlabel("Math Score")
plt.ylabel("Number of Students")

plt.tight_layout()
plt.savefig("charts/histogram.png")
plt.close()


# 3. BOX PLOT
plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df[
        ["math score", "reading score", "writing score"]
    ],
    palette="Set2"
)

plt.title("Comparison of Scores Across Subjects")
plt.xlabel("Subjects")
plt.ylabel("Scores")

plt.tight_layout()
plt.savefig("charts/box_plot.png")
plt.close()


# 4. SCATTER PLOT
plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="math score",
    y="writing score",
    hue="gender"
)

plt.title("Relationship Between Math and Writing Scores")
plt.xlabel("Math Score")
plt.ylabel("Writing Score")

plt.tight_layout()
plt.savefig("charts/scatter_plot.png")
plt.close()


# 5. CORRELATION HEATMAP
plt.figure(figsize=(9, 6))

correlation = df[
    ["math score", "reading score", "writing score"]
].corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Correlation Between Subject Scores")

plt.tight_layout()
plt.savefig("charts/correlation_heatmap.png")
plt.close()


# Final Message
print("\n========== PROJECT COMPLETED ==========")
print("All 5 charts saved successfully in the charts folder!")

print("\nGenerated Charts:")
print("1. Bar Chart")
print("2. Histogram")
print("3. Box Plot")
print("4. Scatter Plot")
print("5. Correlation Heatmap")
