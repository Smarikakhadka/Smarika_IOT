import random
import time
import csv
import os
import threading
from datetime import datetime

# ---------- Launch Dashboard ----------
def run_dashboard():
    os.system("streamlit run dashboard.py")

# ---------- Sensor Simulation ----------
def get_occupancy(hour):
    if 7 <= hour <= 22:
        return random.choice([1, 1, 1, 0])
    return random.choice([0, 0, 1])

def get_energy_usage(hour, occupancy):
    base = random.randint(20, 40)

    if occupancy == 1:
        base += random.randint(20, 60)

    if 18 <= hour <= 22:
        base += random.randint(10, 30)

    return base

def get_temperature(hour):
    return 18 + (hour % 24) + random.randint(-2, 2)

def get_smoke_level():
    return random.choice([0, 0, 0, 0, 1])

# ---------- Logic ----------
def detect_energy_waste(energy, occupancy):
    return occupancy == 0 and energy > 60

def detect_energy_spike(energy):
    return energy > 100

def detect_safety_issue(smoke):
    return smoke == 1

# ---------- FIXED CSV INITIALIZATION ----------
def initialize_csv():
    # 🔥 ALWAYS overwrite file to avoid corruption
    with open("iot_data.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Timestamp", "Hour", "Energy", "Temperature",
            "Occupancy", "Smoke",
            "Energy_Waste", "Energy_Spike", "Safety_Alert"
        ])

def save_data(row):
    with open("iot_data.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(row)

# ---------- MAIN ----------
def run_system():
    print("🚀 Smart Energy Monitoring System Running...\n")

    # Start dashboard automatically
    threading.Thread(target=run_dashboard, daemon=True).start()

    # 🔥 This now resets CSV every run
    initialize_csv()

    while True:
        now = datetime.now()
        hour = now.hour

        occupancy = get_occupancy(hour)
        energy = get_energy_usage(hour, occupancy)
        temperature = get_temperature(hour)
        smoke = get_smoke_level()

        energy_waste = detect_energy_waste(energy, occupancy)
        energy_spike = detect_energy_spike(energy)
        safety_alert = detect_safety_issue(smoke)

        print(f"{now} | Energy: {energy} | Occ: {occupancy}")

        save_data([
            now, hour, energy, temperature,
            occupancy, smoke,
            energy_waste, energy_spike, safety_alert
        ])

        time.sleep(2)

if __name__ == "__main__":
    run_system()