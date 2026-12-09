import pandas as pd
import joblib
import time
import multiprocessing

# Load trained ML model
model = joblib.load("src/flood_model.pkl")


def predict_flood(rainfall_chunk):

    rainfall_df = pd.DataFrame({
        "rainfall": rainfall_chunk
    })

    predictions = model.predict(rainfall_df)

    return predictions.tolist()


if __name__ == "__main__":

    # Load large dataset
    df = pd.read_csv("data/raw/large_flood_data.csv")

    rainfall_data = df["rainfall"].tolist()

    # Divide data into chunks
    chunk_size = (len(rainfall_data) + 3) // 4

    chunks = [
        rainfall_data[i:i + chunk_size]
        for i in range(0, len(rainfall_data), chunk_size)
    ]

    start = time.time()

    # Parallel ML prediction using 4 processes
    with multiprocessing.Pool(processes=4) as pool:

        results_by_chunk = pool.map(
            predict_flood,
            chunks
        )

    predictions = [
        value
        for chunk in results_by_chunk
        for value in chunk
    ]

    end = time.time()

    # Save predictions
    df["predicted_flood"] = predictions

    df.to_csv(
        "results/flood_predictions.csv",
        index=False
    )

    print("\nML + HPC FLOOD PREDICTION RESULTS")
    print("--------------------------------")
    print("Total Records:", len(df))
    print("Total Predictions:", len(predictions))
    print("Flood Predictions:", predictions.count(1))
    print("No Flood Predictions:", predictions.count(0))
    print("Number of Processes: 4")
    print("Execution Time:", end - start, "seconds")

    print("\nPredictions saved successfully!")