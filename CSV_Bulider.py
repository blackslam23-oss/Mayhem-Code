import numpy as np
import pandas as pd
from pathlib import Path

def build_csv(path):
    data = {
        "name": np.array(["Lerato", "Sipho", "Ayesha", "Thabo"]),
        "age": np.array([19, 24, 21, 23]),
        "score": np.random.randint(60, 100, size=4),
        "city": np.array(["Johannesburg", "Pretoria", "Durban", "Cape Town"])
    }
    df = pd.DataFrame(data)
    df.to_csv(path, index=False)
    print(f"Saved {len(df)} rows to {path}")
    return df

def read_csv(path):
    df = pd.read_csv(path)
    print(df)
    print("\nOnly score over 80:")
    print(df.query("score > 80"))
    return df

if __name__ == "__main__":
    csv_path = Path(__file__).parent / "students.csv"
    build_csv(csv_path)
    read_csv(csv_path)