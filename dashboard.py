import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from streamlit_autorefresh import st_autorefresh

# ---------- PAGE CONFIG ----------
st.set_page_config(page_title="Smart Building Dashboard", layout="wide")

# ---------- GLOBAL STYLE ----------
st.markdown("""
<style>
.stApp {
    background-color: #f9fafb;
}

/* Title */
.header-title {
    font-size: 28px;
    font-weight: 600;
    margin-bottom: 0;
}

/* Controls container */
.control-box {
    display: flex;
    justify-content: flex-end;
    gap: 10px;
    align-items: center;
}

/* Buttons */
button {
    border-radius: 8px !important;
    padding: 6px 12px !important;
    font-weight: 500 !important;
}

/* Cards */
.metric-card {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border-left: 6px solid #3b82f6;
    box-shadow: 0px 3px 8px rgba(0,0,0,0.06);
    text-align: center;
    margin-bottom: 15px;
}

.energy { border-left: 6px solid #3b82f6; }
.environment { border-left: 6px solid #10b981; }
.safety { border-left: 6px solid #ef4444; }
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
col1, col2 = st.columns([7, 3])

with col1:
    st.markdown("<div class='header-title'>🏢 Smart Building Monitoring System</div>", unsafe_allow_html=True)

with col2:
    refresh_option = st.selectbox(
        "",
        ["2 sec", "4 sec", "6 sec", "10 sec"],
        index=1,
        label_visibility="collapsed"
    )

    if "paused" not in st.session_state:
        st.session_state.paused = False

    if st.button("⏸ Pause" if not st.session_state.paused else "▶ Resume"):
        st.session_state.paused = not st.session_state.paused

# ---------- REFRESH ----------
refresh_map = {
    "2 sec": 2000,
    "4 sec": 4000,
    "6 sec": 6000,
    "10 sec": 10000
}

if not st.session_state.paused:
    st_autorefresh(interval=refresh_map[refresh_option], key="refresh")

# ---------- STATUS ----------
st.markdown("🟢 **LIVE**" if not st.session_state.paused else "🔴 **PAUSED**")

# ---------- LOAD DATA ----------
@st.cache_data(ttl=2)
def load_data():
    return pd.read_csv("iot_data.csv", parse_dates=["Timestamp"])

data = load_data()

if len(data) < 5:
    st.warning("Waiting for data...")
else:
    data = data.tail(15)
    data["Time"] = data["Timestamp"].dt.strftime("%H:%M:%S")
    latest = data.iloc[-1]

    # ---------- TABS ----------
    tab1, tab2, tab3 = st.tabs(["⚡ Energy", "🌡 Environment", "🚨 Safety"])

    # ================= ENERGY =================
    with tab1:
        st.subheader("⚡ Energy Monitoring")

        colA, colB = st.columns(2)

        with colA:
            st.markdown(f"""
            <div class="metric-card energy">
                <h4>Energy Usage</h4>
                <h2>{latest["Energy"]}</h2>
            </div>
            """, unsafe_allow_html=True)

        waste = int(data["Energy_Waste"].sum())

        with colB:
            st.markdown(f"""
            <div class="metric-card energy">
                <h4>Energy Waste Events</h4>
                <h2>{waste}</h2>
            </div>
            """, unsafe_allow_html=True)

        fig, ax = plt.subplots(figsize=(5, 2.6))
        ax.plot(data["Time"], data["Energy"], linewidth=2.5, marker='o')
        ax.fill_between(range(len(data)), data["Energy"], alpha=0.1)

        ax.set_title("Energy Trend", fontsize=11)
        ax.set_xlabel("Time", fontsize=9)
        ax.set_ylabel("Energy", fontsize=9)

        step = max(len(data)//5, 1)
        ax.set_xticks(range(0, len(data), step))
        ax.set_xticklabels(data["Time"].iloc[::step], rotation=25, fontsize=8)

        ax.grid(True, linestyle='--', alpha=0.4)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)

        plt.tight_layout()
        st.pyplot(fig)

    # ================= ENVIRONMENT =================
    with tab2:
        st.subheader("🌡 Environmental Comfort")

        if latest["Temperature"] > 30:
            comfort = "Too Hot"
        elif latest["Temperature"] < 18:
            comfort = "Too Cold"
        else:
            comfort = "Comfortable"

        colA, colB = st.columns(2)

        with colA:
            st.markdown(f"""
            <div class="metric-card environment">
                <h4>Temperature</h4>
                <h2>{latest["Temperature"]}°C</h2>
            </div>
            """, unsafe_allow_html=True)

        with colB:
            st.markdown(f"""
            <div class="metric-card environment">
                <h4>Comfort</h4>
                <h2>{comfort}</h2>
            </div>
            """, unsafe_allow_html=True)

        fig, ax = plt.subplots(figsize=(5, 2.6))
        ax.plot(data["Time"], data["Temperature"], linewidth=2.5, marker='o')
        ax.fill_between(range(len(data)), data["Temperature"], alpha=0.1)

        ax.set_title("Temperature Trend", fontsize=11)
        ax.set_xlabel("Time", fontsize=9)
        ax.set_ylabel("Temp (°C)", fontsize=9)

        step = max(len(data)//5, 1)
        ax.set_xticks(range(0, len(data), step))
        ax.set_xticklabels(data["Time"].iloc[::step], rotation=25, fontsize=8)

        ax.grid(True, linestyle='--', alpha=0.4)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)

        plt.tight_layout()
        st.pyplot(fig)

    # ================= SAFETY =================
    with tab3:
        st.subheader("🚨 Safety & Occupancy")

        occupancy = "Occupied" if latest["Occupancy"] else "Empty"
        alerts = int(data["Safety_Alert"].sum())

        colA, colB = st.columns(2)

        with colA:
            st.markdown(f"""
            <div class="metric-card safety">
                <h4>Occupancy</h4>
                <h2>{occupancy}</h2>
            </div>
            """, unsafe_allow_html=True)

        with colB:
            st.markdown(f"""
            <div class="metric-card safety">
                <h4>Safety Alerts</h4>
                <h2>{alerts}</h2>
            </div>
            """, unsafe_allow_html=True)

        fig, ax = plt.subplots(figsize=(5, 2.6))
        values = data[["Energy_Waste", "Safety_Alert"]].sum()
        ax.bar(["Energy Waste", "Safety"], values)

        ax.set_title("Alert Summary", fontsize=11)
        ax.set_ylabel("Count", fontsize=9)

        ax.grid(axis='y', linestyle='--', alpha=0.4)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)

        plt.tight_layout()
        st.pyplot(fig)

    st.divider()

    st.subheader("📄 Recent Data")
    st.dataframe(data, use_container_width=True)