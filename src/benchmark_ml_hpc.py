import pandas as pd
import joblib
import time
import multiprocessing

model = joblib.load("src/flood_model.pkl")


def predict_chunk(rainfall_chunk):
    rainfall_df = pd.DataFrame({
        "rainfall": rainfall_chunk
    })

    return model.predict(rainfall_df).tolist()


if __name__ == "__main__":

    df = pd.read_csv("data/raw/large_flood_data.csv")
    rainfall_data = df["rainfall"].tolist()

    # Sequential ML prediction
    start = time.time()

    sequential_predictions = predict_chunk(rainfall_data)

    sequential_time = time.time() - start

    # Divide data into 4 chunks
    chunk_size = (len(rainfall_data) + 3) // 4

    chunks = [
        rainfall_data[i:i + chunk_size]
        for i in range(0, len(rainfall_data), chunk_size)
    ]

    # Parallel ML prediction
    start = time.time()

    with multiprocessing.Pool(processes=4) as pool:
        results = pool.map(predict_chunk, chunks)

    parallel_predictions = [
        value
        for chunk in results
        for value in chunk
    ]

    parallel_time = time.time() - start

    # Performance calculations
    speedup = sequential_time / parallel_time
    efficiency = (speedup / 4) * 100

    # Accuracy against dataset labels
    correct = sum(
        actual == predicted
        for actual, predicted in zip(
            df["flood"].tolist(),
            parallel_predictions
        )
    )

    accuracy = (correct / len(df)) * 100

    print("\nML + HPC PERFORMANCE BENCHMARK")
    print("--------------------------------")
    print("Dataset Size:", len(df))
    print("Sequential Time:", sequential_time)
    print("Parallel Time:", parallel_time)
    print("Speedup:", speedup)
    print("Parallel Efficiency:", efficiency, "%")
    print("Prediction Accuracy:", accuracy, "%")

    print(
        "Sequential and Parallel Results Match:",
        sequential_predictions == parallel_predictions
    )