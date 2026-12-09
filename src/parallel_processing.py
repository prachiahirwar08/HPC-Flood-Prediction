import pandas as pd
import time
import math
import multiprocessing


def calculate_risk_chunk(rainfall_chunk):
    results = []

    for rainfall in rainfall_chunk:
        result = 0

        for i in range(100):
            result += math.sqrt(rainfall + i)

        results.append(result)

    return results


if __name__ == "__main__":

    df = pd.read_csv("data/raw/large_flood_data.csv")
    rainfall_data = df["rainfall"].tolist()

    chunk_size = (len(rainfall_data) + 1) // 4

    chunks = [
        rainfall_data[i:i + chunk_size]
        for i in range(0, len(rainfall_data), chunk_size)
    ]

    start = time.time()

    with multiprocessing.Pool(processes=2) as pool:
        results_by_chunk = pool.map(calculate_risk_chunk, chunks)

    risk_results = [
        value
        for chunk in results_by_chunk
        for value in chunk
    ]

    end = time.time()

    print("Parallel Simulation Results")
    print("Total Records:", len(df))
    print("Total Risk Calculations:", len(risk_results))
    print("Number of Processes:", 2)
    print("Execution Time:", end - start, "seconds")