import pandas as pd 
from sklearn.tree import DecisionTreeClassifier

df=pd.read_csv("data/raw/flood_data.csv")

X=df[["rainfall"]]
Y=df["flood"]
model=DecisionTreeClassifier()
model.fit(X,Y)
print("Machine learning model trained successfullt!")
prediction=model.predict([[150]])
print("Rainfall:150 mm")
print("Flood Prediction:",prediction[0])