import pandas as pd
import time
import math
import multiprocessing


def calculate_risk(rainfall):
    result = 0

    for i in range(100):
        result += math.sqrt(rainfall + i)

    return result


def calculate_chunk(chunk):
    return [calculate_risk(x) for x in chunk]


if __name__ == "__main__":

    df = pd.read_csv("data/raw/large_flood_data.csv")
    rainfall_data = df["rainfall"].tolist()

    print("HPC SCALING BENCHMARK")
    print("---------------------")
    print("Dataset Size:", len(rainfall_data))

    # Sequential execution
    start = time.perf_counter()

    sequential_results = [
        calculate_risk(x) for x in rainfall_data
    ]

    sequential_time = time.perf_counter() - start

    print("\nSequential Time:", sequential_time)

    # Test different process counts
    for workers in [2, 4, 6, 8]:

        chunk_size = (
            len(rainfall_data) + workers - 1
        ) // workers

        chunks = [
            rainfall_data[i:i + chunk_size]
            for i in range(0, len(rainfall_data), chunk_size)
        ]

        start = time.perf_counter()

        with multiprocessing.Pool(processes=workers) as pool:
            results = pool.map(calculate_chunk, chunks)

        parallel_results = [
            value
            for chunk in results
            for value in chunk
        ]

        parallel_time = time.perf_counter() - start

        speedup = sequential_time / parallel_time
        efficiency = (speedup / workers) * 100

        print("\nProcesses:", workers)
        print("Execution Time:", parallel_time)
        print("Speedup:", speedup)
        print("Efficiency:", efficiency, "%")

        print(
            "Results Match:",
            sequential_results == parallel_results
        )