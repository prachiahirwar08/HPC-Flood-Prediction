import pandas as pd
import joblib
from sklearn.tree import DecisionTreeClassifier

# Load training dataset
df = pd.read_csv("data/raw/flood_data.csv")

# Separate input and output
X = df[["rainfall"]]
Y = df["flood"]

# Train model
model = DecisionTreeClassifier(random_state=42)
model.fit(X, Y)

# Save trained model
joblib.dump(model, "src/flood_model.pkl")

print("Machine Learning Model Trained Successfully!")

# Test prediction
prediction = model.predict(pd.DataFrame({"rainfall": [120]}))

print("Rainfall: 120 mm")
print("Flood Prediction:", prediction[0])