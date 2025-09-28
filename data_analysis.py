# data_analysis.py
"""
Analyzing Data with Pandas and Visualizing Results with Matplotlib & Seaborn
Dataset: Iris Dataset
Author: Brian Mbura
"""

# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris

# -------------------------------
# Task 1: Load and Explore Dataset
# -------------------------------

try:
    # Load Iris dataset
    iris = load_iris(as_frame=True)
    df = iris.frame
    df['species'] = df['target'].map({0: 'setosa', 1: 'versicolor', 2: 'virginica'})
    print("✅ Dataset Loaded Successfully!\n")
    
    # Display first 5 rows
    print("First 5 rows:")
    print(df.head(), "\n")

    # Dataset info
    print("Dataset Info:")
    print(df.info(), "\n")

    # Missing values
    print("Missing Values per Column:")
    print(df.isnull().sum(), "\n")

except Exception as e:
    print(f"❌ Error loading dataset: {e}")

# -------------------------------
# Task 2: Basic Data Analysis
# -------------------------------

# Summary statistics
print("📊 Basic Statistics:")
print(df.describe(), "\n")

# Grouping by species
avg_petal_length = df.groupby("species")["petal length (cm)"].mean()
print("Average Petal Length per Species:")
for species, avg in avg_petal_length.items():
    print(f"{species}: {avg:.2f} cm")

# Identify species with longest petals
longest = avg_petal_length.idxmax()
print(f"\n🔥 Species with longest average petals: {longest}\n")

# -------------------------------
# Task 3: Data Visualization
# -------------------------------

# 1. Line Chart (sepal length trend by sample index)
plt.figure(figsize=(8, 5))
for species in df['species'].unique():
    subset = df[df['species'] == species]
    plt.plot(subset.index, subset['sepal length (cm)'], label=species)
plt.title("Sepal Length Trend by Species")
plt.xlabel("Sample Index")
plt.ylabel("Sepal Length (cm)")
plt.legend()
plt.savefig("line_chart.png", dpi=300, bbox_inches="tight")
plt.show()

# 2. Bar Chart (average petal length per species)
plt.figure(figsize=(6, 4))
sns.barplot(x="species", y="petal length (cm)", data=df, estimator="mean", errorbar=None)
plt.title("Average Petal Length per Species")
plt.xlabel("Species")
plt.ylabel("Petal Length (cm)")
plt.savefig("bar_chart.png", dpi=300, bbox_inches="tight")
plt.show()

# 3. Histogram (distribution of sepal width)
plt.figure(figsize=(6, 4))
plt.hist(df["sepal width (cm)"], bins=15, color="skyblue", edgecolor="black")
plt.title("Distribution of Sepal Width")
plt.xlabel("Sepal Width (cm)")
plt.ylabel("Frequency")
plt.savefig("histogram.png", dpi=300, bbox_inches="tight")
plt.show()

# 4. Scatter Plot (petal length vs petal width)
plt.figure(figsize=(6, 4))
sns.scatterplot(x="petal length (cm)", y="petal width (cm)", hue="species", data=df, s=70)
plt.title("Petal Length vs Petal Width")
plt.xlabel("Petal Length (cm)")
plt.ylabel("Petal Width (cm)")
plt.legend(title="Species")
plt.savefig("scatter_plot.png", dpi=300, bbox_inches="tight")
plt.show()

# -------------------------------
# Final Insights
# -------------------------------
print("\n✅ Insights Summary:")
print("- Setosa has the smallest petals → easily distinguishable.")
print("- Virginica has the largest petals overall.")
print("- Sepal features overlap between versicolor and virginica → harder to classify.")
print("- Petal length and width are strongly correlated, useful for classification.")
