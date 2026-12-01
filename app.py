
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Weather & Climate Analysis",
    page_icon="🌦️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# PROFESSIONAL BLUE + TEAL THEME
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #EAF4FC 0%,
        #DCEBFA 50%,
        #F4FAFF 100%
    );
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    color: #142D4E !important;
    font-weight: 700 !important;
}

p, label {
    color: #294765;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #142D4E,
        #205477
    );
}

section[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #D5E5F3;
    padding: 18px;
    border-radius: 14px;
    box-shadow: 0 4px 14px rgba(20,45,78,0.08);
}

.stButton button {
    background: #159B9A;
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
}

.stButton button:hover {
    background: #117E80;
    color: white;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #C5D8EA;
    border-radius: 12px;
}

hr {
    border-color: #B8D2E8;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# LOAD DATASET
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "weather_data.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    numeric_columns = [
        "Temperature",
        "Minimum_Temperature",
        "Maximum_Temperature",
        "Humidity",
        "Rainfall",
        "Wind_Speed",
        "Atmospheric_Pressure"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=["Date", "City", "Temperature"])

    df["Year"] = df["Date"].dt.year
    df["Month"] = df["Date"].dt.month
    df["Month_Name"] = df["Date"].dt.strftime("%b")
    df["Month_Year"] = df["Date"].dt.to_period("M").astype(str)

    return df


try:
    df = load_data()

except Exception as e:
    st.error("Unable to load weather dataset.")
    st.write("Please check that data/weather_data.csv exists.")
    st.exception(e)
    st.stop()


# --------------------------------------------------
# DASHBOARD HEADER
# --------------------------------------------------

st.title("🌦️ Weather & Climate Data Analysis")

st.markdown("""
### Explore Weather Patterns, Temperature Trends and Climate Insights

An interactive dashboard to analyze weather conditions,
rainfall, humidity and temperature across different cities.
""")

st.divider()


# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("🌍 Dashboard Filters")
st.sidebar.markdown("Customize your weather analysis.")

city_options = ["All"] + sorted(df["City"].dropna().unique().tolist())

selected_city = st.sidebar.selectbox(
    "Select City",
    city_options
)

year_options = ["All"] + sorted(
    df["Year"].dropna().unique().tolist(),
    reverse=True
)

selected_year = st.sidebar.selectbox(
    "Select Year",
    year_options
)

weather_options = ["All"] + sorted(
    df["Weather_Condition"].dropna().unique().tolist()
)

selected_weather = st.sidebar.selectbox(
    "Weather Condition",
    weather_options
)

st.sidebar.divider()

st.sidebar.info(
    "Use these filters to explore weather data interactively."
)


# --------------------------------------------------
# FILTER DATA
# --------------------------------------------------

filtered_df = df.copy()

if selected_city != "All":
    filtered_df = filtered_df[
        filtered_df["City"] == selected_city
    ]

if selected_year != "All":
    filtered_df = filtered_df[
        filtered_df["Year"] == selected_year
    ]

if selected_weather != "All":
    filtered_df = filtered_df[
        filtered_df["Weather_Condition"] == selected_weather
    ]

if filtered_df.empty:
    st.warning("No records found for the selected filters.")
    st.stop()


# --------------------------------------------------
# KPI METRICS
# --------------------------------------------------

st.subheader("📊 Weather Overview")

col1, col2, col3, col4 = st.columns(4)

avg_temp = filtered_df["Temperature"].mean()
avg_humidity = filtered_df["Humidity"].mean()
total_rainfall = filtered_df["Rainfall"].sum()
avg_wind = filtered_df["Wind_Speed"].mean()

col1.metric(
    "🌡️ Average Temperature",
    f"{avg_temp:.1f} °C"
)

col2.metric(
    "💧 Average Humidity",
    f"{avg_humidity:.1f}%"
)

col3.metric(
    "🌧️ Total Rainfall",
    f"{total_rainfall:,.1f}"
)

col4.metric(
    "💨 Average Wind Speed",
    f"{avg_wind:.1f}"
)

st.divider()


# --------------------------------------------------
# CHART THEME FUNCTION
# --------------------------------------------------

def apply_theme(fig, title):
    fig.update_layout(
        title=title,
        template="plotly_white",
        paper_bgcolor="#EAF4FC",
        plot_bgcolor="#F5FAFF",
        font=dict(
            family="Arial",
            color="#142D4E",
            size=13
        ),
        title_font=dict(
            color="#142D4E",
            size=19
        ),
        margin=dict(
            l=35,
            r=25,
            t=65,
            b=45
        ),
        legend=dict(
            bgcolor="rgba(255,255,255,0.6)"
        ),
        hoverlabel=dict(
            bgcolor="#142D4E",
            font_color="#FFFFFF"
        )
    )

    fig.update_xaxes(
        gridcolor="#D5E5F3",
        zerolinecolor="#B8D2E8"
    )

    fig.update_yaxes(
        gridcolor="#D5E5F3",
        zerolinecolor="#B8D2E8"
    )

    return fig


# --------------------------------------------------
# CHART 1: CITY TEMPERATURE TREND
# --------------------------------------------------

st.subheader("🌡️ City-wise Temperature Trends")

temperature_trend = (
    filtered_df.groupby(
        ["Month_Year", "City"],
        as_index=False
    )["Temperature"].mean()
)

fig1 = px.line(
    temperature_trend,
    x="Month_Year",
    y="Temperature",
    color="City",
    markers=True,
    color_discrete_sequence=[
        "#159B9A",
        "#2563EB",
        "#F59E0B",
        "#8B5CF6",
        "#E05252"
    ],
    labels={
        "Month_Year": "Month",
        "Temperature": "Temperature (°C)"
    }
)

fig1 = apply_theme(fig1, "Monthly Average Temperature by City")

st.plotly_chart(
    fig1,
    use_container_width=True,
    theme=None
)


# --------------------------------------------------
# CHART 2: MONTHLY RAINFALL
# --------------------------------------------------

st.subheader("🌧️ Monthly Rainfall Analysis")

monthly_rainfall = (
    filtered_df.groupby("Month_Name")["Rainfall"]
    .sum()
    .reindex([
        "Jan", "Feb", "Mar", "Apr",
        "May", "Jun", "Jul", "Aug",
        "Sep", "Oct", "Nov", "Dec"
    ])
    .reset_index()
)

fig2 = px.bar(
    monthly_rainfall,
    x="Month_Name",
    y="Rainfall",
    color="Rainfall",
    color_continuous_scale=[
        "#B8E3F5",
        "#159B9A",
        "#142D4E"
    ],
    labels={
        "Month_Name": "Month",
        "Rainfall": "Total Rainfall"
    }
)

fig2 = apply_theme(fig2, "Monthly Rainfall Distribution")

st.plotly_chart(
    fig2,
    use_container_width=True,
    theme=None
)


# --------------------------------------------------
# CHART 3: WEATHER CONDITION DISTRIBUTION
# --------------------------------------------------

st.subheader("☁️ Weather Condition Distribution")

weather_count = (
    filtered_df["Weather_Condition"]
    .value_counts()
    .reset_index()
)

weather_count.columns = [
    "Weather_Condition",
    "Count"
]

fig3 = px.pie(
    weather_count,
    names="Weather_Condition",
    values="Count",
    hole=0.45,
    color_discrete_sequence=[
        "#159B9A",
        "#2563EB",
        "#F59E0B",
        "#8B5CF6",
        "#E05252",
        "#38A169"
    ]
)

fig3 = apply_theme(fig3, "Weather Condition Distribution")

st.plotly_chart(
    fig3,
    use_container_width=True,
    theme=None
)


# --------------------------------------------------
# CHART 4: TEMPERATURE HISTOGRAM
# --------------------------------------------------

st.subheader("📈 Temperature Distribution")

fig4 = px.histogram(
    filtered_df,
    x="Temperature",
    nbins=30,
    color_discrete_sequence=["#159B9A"],
    labels={
        "Temperature": "Temperature (°C)"
    }
)

fig4 = apply_theme(fig4, "Temperature Frequency Distribution")

st.plotly_chart(
    fig4,
    use_container_width=True,
    theme=None
)


# --------------------------------------------------
# CHART 5: TEMPERATURE VS HUMIDITY
# --------------------------------------------------

st.subheader("💧 Temperature vs Humidity")

fig5 = px.scatter(
    filtered_df,
    x="Temperature",
    y="Humidity",
    color="City",
    opacity=0.65,
    color_discrete_sequence=[
        "#159B9A",
        "#2563EB",
        "#F59E0B",
        "#8B5CF6",
        "#E05252"
    ],
    labels={
        "Temperature": "Temperature (°C)",
        "Humidity": "Humidity (%)"
    }
)

fig5 = apply_theme(fig5, "Relationship Between Temperature and Humidity")

st.plotly_chart(
    fig5,
    use_container_width=True,
    theme=None
)


# --------------------------------------------------
# CHART 6: CITY TEMPERATURE BOXPLOT
# --------------------------------------------------

st.subheader("🏙️ City-wise Temperature Comparison")

fig6 = px.box(
    filtered_df,
    x="City",
    y="Temperature",
    color="City",
    color_discrete_sequence=[
        "#159B9A",
        "#2563EB",
        "#F59E0B",
        "#8B5CF6",
        "#E05252"
    ],
    labels={
        "City": "City",
        "Temperature": "Temperature (°C)"
    }
)

fig6 = apply_theme(fig6, "Temperature Distribution Across Cities")

st.plotly_chart(
    fig6,
    use_container_width=True,
    theme=None
)


# --------------------------------------------------
# CHART 7: TEMPERATURE AND RAINFALL
# --------------------------------------------------

st.subheader("🌡️ Temperature and Rainfall Comparison")

monthly_weather = (
    filtered_df.groupby("Month_Year", as_index=False)
    .agg({
        "Temperature": "mean",
        "Rainfall": "sum"
    })
)

fig7 = make_subplots(
    specs=[[{"secondary_y": True}]]
)

fig7.add_trace(
    go.Scatter(
        x=monthly_weather["Month_Year"],
        y=monthly_weather["Temperature"],
        name="Average Temperature",
        mode="lines+markers",
        line=dict(
            color="#159B9A",
            width=3
        )
    ),
    secondary_y=False
)

fig7.add_trace(
    go.Bar(
        x=monthly_weather["Month_Year"],
        y=monthly_weather["Rainfall"],
        name="Total Rainfall",
        marker_color="#2563EB",
        opacity=0.45
    ),
    secondary_y=True
)

fig7.update_yaxes(
    title_text="Temperature (°C)",
    secondary_y=False
)

fig7.update_yaxes(
    title_text="Rainfall",
    secondary_y=True
)

fig7 = apply_theme(
    fig7,
    "Monthly Temperature vs Rainfall"
)

st.plotly_chart(
    fig7,
    use_container_width=True,
    theme=None
)


# --------------------------------------------------
# CHART 8: CORRELATION HEATMAP
# --------------------------------------------------

st.subheader("🔗 Weather Variables Correlation")

correlation_columns = [
    "Temperature",
    "Minimum_Temperature",
    "Maximum_Temperature",
    "Humidity",
    "Rainfall",
    "Wind_Speed",
    "Atmospheric_Pressure"
]

correlation_data = filtered_df[
    correlation_columns
].corr()

fig8 = px.imshow(
    correlation_data,
    text_auto=".2f",
    color_continuous_scale=[
        "#2563EB",
        "#F5FAFF",
        "#159B9A"
    ],
    zmin=-1,
    zmax=1,
    aspect="auto"
)

fig8 = apply_theme(fig8, "Weather Variables Correlation Heatmap")

st.plotly_chart(
    fig8,
    use_container_width=True,
    theme=None
)


# --------------------------------------------------
# DATASET PREVIEW
# --------------------------------------------------

st.divider()

st.subheader("📋 Weather Dataset Preview")

st.write(
    f"Showing {len(filtered_df):,} records"
)

st.dataframe(
    filtered_df,
    use_container_width=True,
    height=350
)


# --------------------------------------------------
# DOWNLOAD DATA
# --------------------------------------------------

st.subheader("📥 Download Filtered Weather Data")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download CSV Dataset",
    data=csv_data,
    file_name="weather_analysis_data.csv",
    mime="text/csv"
)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown("""
<div style="
    text-align:center;
    padding:18px;
    background:#142D4E;
    border-radius:12px;
">
    <h4 style="color:white;">
        🌦️ Weather & Climate Data Analysis
    </h4>
    <p style="color:#D6E9FA;">
        Built with Python, Pandas, Plotly and Streamlit
    </p>
    <p style="color:#D6E9FA;">
        Data Analytics Project | 2026
    </p>
</div>
""", unsafe_allow_html=True)
