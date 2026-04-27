import random
import time
import csv
import os
import threading
from datetime import datetime

# ---------- DASHBOARD LAUNCH ----------
def run_dashboard():
    os.system("venv\\Scripts\\python -m streamlit run dashboard.py")

# ---------- CSV INIT ----------
def initialize_csv():
    with open("iot_data.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Timestamp", "Hour",
            "Energy", "Temperature",
            "Occupancy", "Smoke",
            "Energy_Waste", "Energy_Spike", "Safety_Alert"
        ])

def save_data(row):
    with open("iot_data.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(row)

# ---------- SENSOR SIMULATION ----------

def get_occupancy(hour):
    # More people during day/evening
    if 7 <= hour <= 22:
        return random.choice([1, 1, 1, 0])
    return random.choice([0, 0, 1])

def get_energy(hour, occupancy):
    base = random.randint(20, 40)

    if occupancy == 1:
        base += random.randint(20, 50)

    if 18 <= hour <= 22:
        base += random.randint(10, 30)

    return base

def get_temperature(hour):
    # Day-night variation
    base = 18 + (hour % 10)
    return base + random.randint(-2, 3)

def get_smoke():
    # Rare event
    return random.random() > 0.95

# ---------- LOGIC ----------

def detect_energy_waste(energy, occupancy):
    return occupancy == 0 and energy > 60

def detect_energy_spike(energy):
    return energy > 100

def detect_safety(smoke):
    return smoke

# ---------- MAIN SYSTEM ----------

def run_system():
    print("🚀 Smart Building System Running...\n")

    initialize_csv()

    # Start dashboard
    threading.Thread(target=run_dashboard, daemon=True).start()

    count = 0

    while True:
        now = datetime.now()
        hour = now.hour

        # --------- DATA ---------
        occupancy = get_occupancy(hour)
        energy = get_energy(hour, occupancy)
        temp = get_temperature(hour)
        smoke = get_smoke()

        # --------- LOGIC ---------
        energy_waste = detect_energy_waste(energy, occupancy)
        energy_spike = detect_energy_spike(energy)
        safety_alert = detect_safety(smoke)

        # --------- PRINT ---------
        print(f"{now} | Energy:{energy} | Temp:{temp} | Occ:{occupancy} | Smoke:{smoke}")

        if energy_waste:
            print("⚠️ Energy Waste Detected")
        if energy_spike:
            print("⚡ Energy Spike Detected")
        if safety_alert:
            print("🔥 Safety Alert")

        print("-" * 50)

        # --------- SAVE ---------
        save_data([
            now, hour,
            energy, temp,
            occupancy, smoke,
            energy_waste, energy_spike, safety_alert
        ])

        count += 1

        # Reset dataset every 15 points (sliding window feel)
        if count >= 15:
            initialize_csv()
            count = 0

        time.sleep(2)

# ---------- RUN ----------
if __name__ == "__main__":
    run_system()