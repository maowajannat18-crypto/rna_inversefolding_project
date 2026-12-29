
from datasets import load_dataset
import pandas as pd

# Load Eterna100-v2
dataset = load_dataset("koodli/eterna100-v2")

# Convert train split to pandas
df = dataset["train"].to_pandas()

# Save CSV
df.to_csv("eterna100_v2.csv", index=False)

print("Dataset downloaded successfully!")
print("Shape:", df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 5 puzzles:")
print(
    df[
        [
            "Puzzle #",
            "Puzzle Name",
            "Secondary Structure V2",
            "Sample Solution (V2/Vienna2)"
        ]
    ].head()
)
