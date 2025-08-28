# ------------------------------------------------------
# Unemployment Analysis in India - Mohammed Sawood M
# CodeAlpha Data Science Internship | Task 2
# ------------------------------------------------------

# 📌 Importing Required Libraries
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')

# 🔍 Step 1: Load the Unemployment Data
# Replace the path with your actual dataset file if needed
df = pd.read_csv(r"D:\Sawood\unemployment in India.csv")


# 🧼 Step 2: Data Cleaning & Preprocessing
print("\n🔹 Dataset Preview:\n")
print(df.head())

print("\n🔹 Dataset Info:\n")
print(df.info())

# Renaming columns for consistency
df.columns = ['States', 'Date', 'Frequency', 'Estimated Unemployment Rate (%)',
              'Estimated Employed', 'Estimated Labour Participation Rate (%)', 'Region']

# Convert 'Date' to datetime format
df['Date'] = pd.to_datetime(df['Date'])

# Check for missing values
print("\n🔹 Missing Values:\n")
print(df.isnull().sum())

# 🧪 Step 3: Exploratory Data Analysis (EDA)

# State-wise Unemployment Rate
plt.figure(figsize=(12, 6))
sns.barplot(x='Estimated Unemployment Rate (%)', y='States', data=df.sort_values(by='Estimated Unemployment Rate (%)', ascending=False))
plt.title("State-wise Unemployment Rate in India")
plt.xlabel("Unemployment Rate (%)")
plt.ylabel("States")
plt.tight_layout()
plt.show()

# 📅 Unemployment Rate over Time
plt.figure(figsize=(12, 6))
sns.lineplot(x='Date', y='Estimated Unemployment Rate (%)', hue='Region', data=df)
plt.title("Unemployment Rate Over Time by Region")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")
plt.legend(title='Region', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()

# 📊 Labour Participation Rate over Time
plt.figure(figsize=(12, 6))
sns.lineplot(x='Date', y='Estimated Labour Participation Rate (%)', hue='Region', data=df)
plt.title("Labour Participation Rate Over Time")
plt.xlabel("Date")
plt.ylabel("Participation Rate (%)")
plt.tight_layout()
plt.show()

# 😷 Step 4: Impact of COVID-19 on Unemployment
covid_period = df[df['Date'].between('2020-03-01', '2021-12-31')]

plt.figure(figsize=(12, 6))
sns.lineplot(x='Date', y='Estimated Unemployment Rate (%)', hue='Region', data=covid_period)
plt.title("Impact of COVID-19 on Unemployment (2020–2021)")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")
plt.tight_layout()
plt.show()

# 🧠 Step 5: Summary Insights
print("\n📌 Key Insights:")
print("1. Unemployment rate peaked around the early months of COVID-19 in 2020.")
print("2. Significant regional variation observed – some states were more affected than others.")
print("3. Labour participation saw a dip during COVID lockdowns and recovered slowly.")
print("4. Seasonal patterns show higher unemployment in some quarters (e.g., monsoon/off-season).")

