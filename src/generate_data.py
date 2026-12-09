import pandas as pd 
data={
"rainfall":[20,45,120,150],
"flood":[0,0,1,1]
}
df=pd.DataFrame(data)
print("Complete Dataset:")
print(df)

print("\nFirst 2 rows:")
print(df.head(2))

print("\nDataset information:")
print(df.shape)

df.to_csv("data/raw/flood_data.csv",index=False)
print("Dataset saved successfully!")