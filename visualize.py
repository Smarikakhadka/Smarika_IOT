import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("iot_data.csv")
data["Timestamp"] = pd.to_datetime(data["Timestamp"])

plt.figure()
plt.plot(data["Timestamp"], data["Energy"])
plt.title("Energy Consumption")
plt.xlabel("Time")
plt.ylabel("Energy")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()