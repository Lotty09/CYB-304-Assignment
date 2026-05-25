import pandas as pd

# Load CSV (Pointed to data.csv)
data = pd.read_csv("data.csv")
print(data.head())
print(data.info())

# Real-world: Bank transaction reports, audit records