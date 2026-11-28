
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create output folder
os.makedirs("outputs", exist_ok=True)

# Load dataset
df = pd.read_csv("data/weather_data.csv")

df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month
df["Month_Name"] = df["Date"].dt.month_name()

# Month order
months = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

sns.set_theme(style="whitegrid")

# 1. Multiple Line Plot - City-wise Temperature
plt.figure(figsize=(12, 6))

for city in df["City"].unique():
    city_data = df[df["City"] == city]
    monthly = city_data.groupby("Month")["Temperature"].mean()
    plt.plot(monthly.index, monthly.values, marker="o", label=city)

plt.title("City-wise Monthly Temperature Analysis")
plt.xlabel("Month")
plt.ylabel("Temperature (°C)")
plt.xticks(range(1, 13), months, rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig("outputs/01_city_temperature.png")
plt.close()


# 2. Bar Plot - Monthly Rainfall
monthly_rainfall = (
    df.groupby("Month")["Rainfall"].mean()
    .reindex(range(1, 13))
)

plt.figure(figsize=(12, 6))
plt.bar(months, monthly_rainfall.values)
plt.title("Average Monthly Rainfall")
plt.xlabel("Month")
plt.ylabel("Average Rainfall")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/02_monthly_rainfall.png")
plt.close()


# 3. Pie Chart - Weather Condition Distribution
weather_counts = df["Weather_Condition"].value_counts()

plt.figure(figsize=(8, 8))
plt.pie(
    weather_counts.values,
    labels=weather_counts.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Weather Condition Distribution")
plt.savefig("outputs/03_weather_distribution.png")
plt.close()


# 4. Histogram - Temperature Distribution
plt.figure(figsize=(10, 6))
plt.hist(df["Temperature"], bins=30, edgecolor="black")
plt.title("Temperature Distribution")
plt.xlabel("Temperature (°C)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("outputs/04_temperature_histogram.png")
plt.close()


# 5. Scatter Plot - Temperature vs Humidity
plt.figure(figsize=(10, 6))
sns.scatterplot(
    data=df,
    x="Temperature",
    y="Humidity",
    hue="City",
    alpha=0.6
)
plt.title("Temperature vs Humidity")
plt.tight_layout()
plt.savefig("outputs/05_temperature_humidity.png")
plt.close()


# 6. Box Plot - City-wise Temperature
plt.figure(figsize=(10, 6))
sns.boxplot(
    data=df,
    x="City",
    y="Temperature"
)
plt.title("City-wise Temperature Distribution")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("outputs/06_city_temperature_boxplot.png")
plt.close()


# 7. Twin Y-axis - Temperature vs Rainfall
monthly = df.groupby("Month").agg({
    "Temperature": "mean",
    "Rainfall": "mean"
}).reindex(range(1, 13))

fig, ax1 = plt.subplots(figsize=(12, 6))

ax1.plot(
    months,
    monthly["Temperature"],
    color="blue",
    marker="o"
)
ax1.set_xlabel("Month")
ax1.set_ylabel("Temperature (°C)", color="blue")

ax2 = ax1.twinx()

ax2.bar(
    months,
    monthly["Rainfall"],
    alpha=0.3,
    color="orange"
)
ax2.set_ylabel("Rainfall", color="orange")

plt.title("Monthly Temperature vs Rainfall")
plt.xticks(rotation=45)
fig.tight_layout()
plt.savefig("outputs/07_temperature_rainfall.png")
plt.close()


# 8. Heatmap - Weather Correlation
numeric_data = df[
    [
        "Temperature",
        "Minimum_Temperature",
        "Maximum_Temperature",
        "Humidity",
        "Rainfall",
        "Wind_Speed",
        "Atmospheric_Pressure"
    ]
]

correlation = numeric_data.corr()

plt.figure(figsize=(10, 7))
sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)
plt.title("Weather Variables Correlation Heatmap")
plt.tight_layout()
plt.savefig("outputs/08_weather_correlation.png")
plt.close()

print("All 8 Visualizations Created Successfully!")
print("Charts saved in outputs folder.")
