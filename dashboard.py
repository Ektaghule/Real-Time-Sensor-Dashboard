import streamlit as st
import pandas as pd
import time
import plotly.express as px

# Page config
st.set_page_config(layout="wide")
st.title("Real-Time Sensor Dashboard")

# Placeholders
metric_placeholder = st.empty()
chart_placeholder = st.empty()

while True:
    try:
        # Read data
        df = pd.read_csv("output/data.csv")

        # Metrics
        col1, col2 = metric_placeholder.columns(2)
        col1.metric("Temperature 🌡️", df["temperature"].iloc[-1])
        col2.metric("Humidity 💧", df["humidity"].iloc[-1])

        # Plotly Graph
        fig = px.line(
            df,
            y=["temperature", "humidity"],
            title="Live Sensor Data",
        )

        # Styling (dark theme look)
        fig.update_layout(
            template="plotly_dark",
            xaxis_title="Time",
            yaxis_title="Values",
        )

        # Show graph
        chart_placeholder.plotly_chart(fig, use_container_width=True)

        # Refresh
        time.sleep(2)

    except Exception as e:
        st.write("Waiting for data...")