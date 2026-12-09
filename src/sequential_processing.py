import pandas as pd
import time
import math


def calculate_risk(rainfall):
    result = 0

    for i in range(100):
        result += math.sqrt(rainfall + i)

    return result


df = pd.read_csv("data/raw/large_flood_data.csv")

start = time.time()

risk_results = []

for rainfall in df["rainfall"]:
    risk = calculate_risk(rainfall)
    risk_results.append(risk)

end = time.time()

print("Sequential Simulation Results")
print("Total Records:", len(df))
print("Total Risk Calculations:", len(risk_results))
print("Execution Time:", end - start, "seconds")