import pandas as pd
import os

csv_folder = "data/raw"
os.makedirs(csv_folder, exist_ok=True)
files = [f for f in os.listdir(csv_folder) if f.endswith('.csv')]

if not files:
    print("No CSV files found in data/raw folder")
else:
    for file in files:
        df = pd.read_csv(os.path.join(csv_folder, file))
        print(f"\n--- {file} ---")
        print("Shape:", df.shape)
        print("Dtypes:\n", df.dtypes)
        print("Head:\n", df.head())