# PLP-WEEK-7-Assignment

# Iris Dataset Analysis Project

## Introduction
This project presents an analysis of the well-known Iris dataset using Python's data analysis and visualization libraries. 
The purpose of the analysis is to demonstrate the process of loading, exploring, analyzing, and visualizing a dataset. 
The Iris dataset is particularly suitable for this task as it is widely used in machine learning and data science education.

## Objectives
The specific objectives of the project are as follows:
1. To load and explore the Iris dataset using pandas.
2. To conduct basic descriptive statistical analysis of the dataset.
3. To create appropriate visualizations to better understand the dataset.
4. To draw meaningful insights from both the numerical and visual analyses.

## Methodology

### Data Loading and Exploration
- The dataset was loaded using `sklearn.datasets.load_iris()` and converted into a pandas DataFrame.
- The structure of the dataset, including data types and missing values, was explored.
- No missing values were detected, confirming that the dataset is clean and ready for analysis.

### Basic Data Analysis
- Descriptive statistics (mean, median, standard deviation, minimum, and maximum) were computed for the numerical features.
- The dataset was grouped by species, and the average petal length for each species was calculated.
- The analysis revealed that *Iris Virginica* has the longest petals on average, while *Iris Setosa* has the smallest.

### Data Visualization
Four different types of plots were generated using Matplotlib and Seaborn to enhance understanding of the dataset:

1. **Line Chart**: Displaying the trends of sepal length across species.
2. **Bar Chart**: Comparing the average petal length among the three species.
3. **Histogram**: Showing the distribution of sepal width values.
4. **Scatter Plot**: Visualizing the relationship between petal length and petal width, color-coded by species.

Each visualization was carefully labeled with appropriate titles, axis labels, and legends.

## Findings and Insights
- *Iris Setosa* is easily distinguishable due to its significantly smaller petal dimensions.
- *Iris Virginica* consistently exhibits the largest petal dimensions among the three species.
- There is notable overlap in sepal measurements between *Iris Versicolor* and *Iris Virginica*, which could make classification challenging when relying solely on sepal dimensions.
- A strong positive correlation exists between petal length and petal width, suggesting that these features are critical for species classification.

## Deliverables
The following files are included in the submission:
- `data_analysis.py`: Python script containing the full analysis and visualization code.
- `line_chart.png`: Visualization of sepal length trends across species.
- `bar_chart.png`: Visualization of average petal length per species.
- `histogram.png`: Visualization of sepal width distribution.
- `scatter_plot.png`: Visualization of the relationship between petal length and petal width.
- `README.md`: This project documentation.

## Conclusion
This project successfully demonstrated the application of Python libraries such as pandas, matplotlib, seaborn, and scikit-learn in conducting a comprehensive data analysis workflow. The combination of descriptive statistics and visualizations provided valuable insights into the Iris dataset. The findings reinforce the importance of petal measurements in distinguishing species within the dataset.
