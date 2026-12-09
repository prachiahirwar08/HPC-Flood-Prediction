import pandas as pd
import random

print("Generating 1 million rainfall records...")

data = {
    "rainfall": [random.randint(0, 300) for _ in range(1000000)]
}

df = pd.DataFrame(data)

df["flood"] = (df["rainfall"] > 100).astype(int)

df.to_csv("data/raw/large_flood_data.csv", index=False)

print("Dataset created successfully!")
print("Total records:", len(df))