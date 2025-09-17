# 📊 CORD-19 Data Analysis & Streamlit App

Welcome to my **CORD-19 Research Paper Analysis** project! This repository contains my assignment work for exploring the CORD-19 dataset and building a simple interactive web application using Streamlit.

---

## 🎯 Assignment Overview

This project focuses on:

- Loading and exploring a real-world dataset
- Performing basic data cleaning and preparation
- Creating meaningful visualizations
- Building an interactive Streamlit application
- Presenting insights effectively

---

## 📝 Dataset

We worked with the `metadata.csv` file from the [CORD-19 dataset](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge), which contains:

- Paper titles and abstracts
- Publication dates
- Authors and journals
- Source information

> ⚠️ Note: The full dataset is large. For this assignment, only the `metadata.csv` file or a sample was used.

---

## 🛠 Tools & Technologies

- **Python 3.7+**
- **pandas** (data manipulation)
- **matplotlib & seaborn** (visualization)
- **Streamlit** (interactive web app)
- **Jupyter Notebook** (optional, for exploration)

---

## 🚀 Step-by-Step Tasks

### Part 1: Data Loading & Exploration
- Downloaded and loaded `metadata.csv` into a Pandas DataFrame
- Examined first few rows and dataset structure
- Checked for missing values and data types
- Generated basic statistics for numerical columns

### Part 2: Data Cleaning & Preparation
- Handled missing data (removal or filling)
- Created a cleaned version of the dataset
- Converted date columns to `datetime`
- Extracted publication year for time-based analysis
- Created new columns such as `abstract_word_count`

### Part 3: Data Analysis & Visualization
- Counted papers by publication year
- Identified top journals publishing COVID-19 research
- Found most frequent words in paper titles
- Created visualizations:
  - 📈 Publications over time
  - 📊 Top publishing journals
  - ☁️ Word cloud of titles
  - 🗂 Distribution of papers by source

### Part 4: Streamlit Application
- Built an interactive app to explore the dataset
- Features include:
  - Slider to filter by year
  - Dropdown for journals or sources
  - Display of key visualizations
  - Sample of the dataset
- Example:

```python
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("CORD-19 Data Explorer")
st.write("Explore COVID-19 research papers interactively")


🏆 Expected Outcomes:
By completing this assignment, I have:

Analyzed over 1 million records in the CORD-19 dataset

Generated interactive visualizations

Built a Streamlit app to showcase findings

Gained hands-on experience with data science workflow

year_range = st.slider("Select year range", 2019, 2022, (2020, 2021))
# Visualizations update dynamically based on selection

💻 How to Run:

1. Clone this repo:
git clone https://github.com/DawitTesfaye-Developer/Frameworks_Assignment.git
cd Frameworks_Assignment

2.Create a virtual environment:
python3 -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows

3.Install dependencies:
pip install -r requirements.txt

4.Run the Streamlit app:
streamlit run wk-8.py


