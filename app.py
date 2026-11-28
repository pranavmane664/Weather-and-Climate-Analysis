
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="Weather Analytics Dashboard",
    page_icon="🌦️",
    layout="wide"
)

st.title("🌦️ Weather and Climate Analytics Dashboard")

st.write(
    "Explore temperature, rainfall, humidity "
    "and weather patterns across different cities."
)

# Load Dataset
df = pd.read_csv("data/weather_data.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Sidebar Filters
st.sidebar.header("Dashboard Filters")

cities = ["All"] + sorted(df["City"].unique().tolist())

selected_city = st.sidebar.selectbox(
    "Select City",
    cities
)

min_date = df["Date"].min().date()
max_date = df["Date"].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

filtered_df = df.copy()

if selected_city != "All":
    filtered_df = filtered_df[
        filtered_df["City"] == selected_city
    ]

if len(date_range) == 2:
    filtered_df = filtered_df[
        (filtered_df["Date"].dt.date >= date_range[0]) &
        (filtered_df["Date"].dt.date <= date_range[1])
    ]

if filtered_df.empty:
    st.warning("No data available for selected filters.")
    st.stop()

# KPI Cards
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Average Temperature",
    f"{filtered_df['Temperature'].mean():.2f} °C"
)

col2.metric(
    "Maximum Temperature",
    f"{filtered_df['Temperature'].max():.2f} °C"
)

col3.metric(
    "Total Rainfall",
    f"{filtered_df['Rainfall'].sum():.2f}"
)

col4.metric(
    "Average Humidity",
    f"{filtered_df['Humidity'].mean():.2f}%"
)

st.divider()

# Temperature Trend
st.subheader("Temperature Trend")

temperature_trend = (
    filtered_df.groupby("Date")["Temperature"].mean()
)

fig, ax = plt.subplots(figsize=(12, 4))
ax.plot(temperature_trend.index, temperature_trend.values)
ax.set_xlabel("Date")
ax.set_ylabel("Temperature (°C)")
ax.grid(True)

st.pyplot(fig)
plt.close(fig)

# Monthly Rainfall
st.subheader("Monthly Rainfall")

monthly_rainfall = (
    filtered_df.assign(
        Month=filtered_df["Date"].dt.month
    )
    .groupby("Month")["Rainfall"].mean()
)

fig, ax = plt.subplots(figsize=(10, 4))
monthly_rainfall.plot(kind="bar", ax=ax)
ax.set_xlabel("Month")
ax.set_ylabel("Average Rainfall")
st.pyplot(fig)
plt.close(fig)

# Weather Condition Distribution
col1, col2 = st.columns(2)

with col1:
    st.subheader("Weather Condition Distribution")

    weather_counts = filtered_df[
        "Weather_Condition"
    ].value_counts()

    fig, ax = plt.subplots()
    ax.pie(
        weather_counts.values,
        labels=weather_counts.index,
        autopct="%1.1f%%"
    )
    st.pyplot(fig)
    plt.close(fig)

with col2:
    st.subheader("Temperature vs Humidity")

    fig, ax = plt.subplots()
    sns.scatterplot(
        data=filtered_df,
        x="Temperature",
        y="Humidity",
        hue="City",
        ax=ax
    )
    st.pyplot(fig)
    plt.close(fig)

# Correlation Heatmap
st.subheader("Weather Correlation Heatmap")

numeric_cols = [
    "Temperature",
    "Minimum_Temperature",
    "Maximum_Temperature",
    "Humidity",
    "Rainfall",
    "Wind_Speed",
    "Atmospheric_Pressure"
]

fig, ax = plt.subplots(figsize=(10, 6))

sns.heatmap(
    filtered_df[numeric_cols].corr(),
    annot=True,
    cmap="coolwarm",
    ax=ax
)

st.pyplot(fig)
plt.close(fig)

# Raw Data
st.subheader("Weather Dataset")
st.dataframe(filtered_df, use_container_width=True)

st.success("Weather Dashboard Loaded Successfully!")
