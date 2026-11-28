
import pandas as pd
import numpy as np
import os

# Load Dataset
df = pd.read_csv("data/weather_data.csv")

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

print("========== DATA CLEANING ==========")

# Dataset Information
print("\nDataset Information:")
print(df.info())

# Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate Records
print("\nDuplicate Records:", df.duplicated().sum())

# Remove Duplicates
df = df.drop_duplicates()

# Extract Month and Year
df["Month"] = df["Date"].dt.month
df["Month_Name"] = df["Date"].dt.month_name()
df["Year"] = df["Date"].dt.year

print("\n========== BUSINESS QUESTIONS ==========")

# 1. Which month has highest temperature?
monthly_temp = df.groupby("Month_Name")[
    "Temperature"
].mean().sort_values(ascending=False)

print("\n1. Highest Average Temperature Month:")
print(monthly_temp.head(1))

# 2. Which city receives highest rainfall?
city_rainfall = df.groupby("City")[
    "Rainfall"
].sum().sort_values(ascending=False)

print("\n2. City with Highest Rainfall:")
print(city_rainfall.head(1))

# 3. Humidity change with temperature
humidity_temp = df[
    ["Temperature", "Humidity"]
].corr()

print("\n3. Temperature vs Humidity Correlation:")
print(humidity_temp)

# 4. Which months receive most rainfall?
monthly_rainfall = df.groupby("Month_Name")[
    "Rainfall"
].mean().sort_values(ascending=False)

print("\n4. Monthly Rainfall:")
print(monthly_rainfall)

# 5. Wind Speed and Temperature Relationship
wind_temp = df[
    ["Wind_Speed", "Temperature"]
].corr()

print("\n5. Wind Speed vs Temperature:")
print(wind_temp)

# 6. City with Highest Average Temperature
city_temperature = df.groupby("City")[
    "Temperature"
].mean().sort_values(ascending=False)

print("\n6. Highest Average Temperature City:")
print(city_temperature)

# 7. Monthly Temperature and Rainfall
monthly_comparison = df.groupby(
    "Month_Name"
).agg({
    "Temperature": "mean",
    "Rainfall": "mean"
})

print("\n7. Monthly Temperature and Rainfall:")
print(monthly_comparison)

# 8. Atmospheric Pressure and Weather Conditions
pressure_weather = df.groupby(
    "Weather_Condition"
)["Atmospheric_Pressure"].mean()

print("\n8. Pressure by Weather Condition:")
print(pressure_weather)

# Save Cleaned Dataset
os.makedirs("outputs", exist_ok=True)

df.to_csv(
    "outputs/cleaned_weather_data.csv",
    index=False
)

print("\nAnalysis Completed Successfully!")
