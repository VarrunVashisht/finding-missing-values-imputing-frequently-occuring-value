# Finding Missing Values in Data (Data Wrangling Lab)

## 📌 Overview

This repository focuses on **handling missing values in datasets** using Python as part of a **data wrangling beginner lab**.

The lab walks through the **entire missing-value workflow** used in real data analyst roles:
- Detecting missing values
- Measuring how much data is missing
- Visualizing missing patterns
- Imputing missing values correctly
- Verifying data after cleaning

The dataset used comes from a **Stack Overflow survey** and intentionally contains missing entries for learning purposes.

---

## 🧠 What Are Missing Values?

Missing values occur when information is not recorded or provided.  
They usually appear as empty fields or `NaN` values in datasets.

### Why Missing Values Matter

Ignoring missing values can:
- Distort averages and statistics
- Mislead visualizations
- Produce unreliable analysis results

📌 **Industry Standard:**  
Missing values must always be identified and handled before analysis.

---

## 🎯 Learning Objectives

By completing this lab, you will be able to:

- Identify missing values across an entire dataset
- Count missing values column by column
- Visually inspect missing data patterns
- Impute missing categorical values using appropriate strategies
- Validate and explain data cleaning decisions

These are **foundational skills for data analysts and data scientists**.

---

## 🛠 Tools & Libraries

This lab uses the following Python libraries:

- pandas (data manipulation)
- matplotlib (visualization)
- seaborn (advanced visualizations)

> All required libraries can be installed once using pip.

---

## 📂 Dataset Information

- Source: Stack Overflow Developer Survey (educational subset)
- Format: CSV
- Characteristics:
  - Multiple columns
  - Categorical and numerical data
  - Intentionally missing values for practice

The dataset is loaded directly from a remote URL.

---

## 🔍 Lab Tasks Overview

### 1️⃣ Dataset Exploration
- Inspect dataset structure
- Review column data types
- Understand non-null value counts

### 2️⃣ Missing Value Identification
- Detect which columns contain missing values
- Quantify missing entries per column

### 3️⃣ Missing Data Visualization
- Use heatmaps to visually identify missing patterns
- Assess whether missing data is random or concentrated

### 4️⃣ Column-Specific Analysis
- Focus on individual columns (e.g., Employment)
- Measure how many responses are missing

### 5️⃣ Imputation Strategy
- Identify the most frequent category in a column
- Use it to replace missing values
- Maintain data consistency

### 6️⃣ Post-Cleaning Validation
- Confirm missing values have been handled
- Compare distributions before and after imputation

---

## 📊 Expected Outcomes

After completing the lab:
- No missing values remain in the selected categorical column
- Visualizations show complete and consistent data
- Dataset is ready for further analysis or modeling

---

## ✅ Skills Gained

- Data cleaning and preparation
- Handling real-world incomplete datasets
- Practical data visualization interpretation
- Communicating data quality improvements

These skills are **directly applicable to real analytics projects**.

---

## 🔜 Next Steps

Suggested follow-up topics:
- Data normalization
- Exploratory Data Analysis (EDA)
- Feature engineering
- Advanced data visualization
- Dashboard creation
- Capstone projects

---

## Author
Varrun Vashisht
