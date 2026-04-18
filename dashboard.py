import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Smart Energy Dashboard", layout="wide")

st.title("🏢 Smart Energy Monitoring Dashboard")

@st.cache_data(ttl=2)
def load_data():
    return pd.read_csv("iot_data.csv", parse_dates=["Timestamp"])

data = load_data()

if len(data) < 2:
    st.warning("Waiting for data...")
else:
    # 🔥 SLIDING WINDOW (LAST 15 DATA POINTS)
    data = data.tail(15)

    latest = data.iloc[-1]

    # ---------- KPI ----------
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("⚡ Energy", latest["Energy"])
    col2.metric("🌡 Temp", f"{latest['Temperature']}°C")
    col3.metric("👥 Occupancy", "Occupied" if latest["Occupancy"] else "Empty")
    col4.metric("🔥 Alerts", int(data["Safety_Alert"].sum()))

    st.divider()

    # ---------- ENERGY GRAPH ----------
    st.subheader("📊 Energy (Last 15 Readings)")
    fig1, ax1 = plt.subplots()
    ax1.plot(data["Timestamp"], data["Energy"], marker='o')
    ax1.set_xlabel("Time")
    ax1.set_ylabel("Energy")
    plt.xticks(rotation=45)
    st.pyplot(fig1)

    # ---------- TEMPERATURE GRAPH ----------
    st.subheader("🌡 Temperature Trend")
    fig2, ax2 = plt.subplots()
    ax2.plot(data["Timestamp"], data["Temperature"], marker='o')
    ax2.set_xlabel("Time")
    ax2.set_ylabel("Temperature")
    plt.xticks(rotation=45)
    st.pyplot(fig2)

    # ---------- ALERT SUMMARY ----------
    st.subheader("🚨 Alerts Summary")

    alerts = data[["Energy_Waste", "Energy_Spike", "Safety_Alert"]].sum()

    st.bar_chart(alerts)

    # ---------- RAW DATA ----------
    st.subheader("📄 Latest Data")
    st.dataframe(data)