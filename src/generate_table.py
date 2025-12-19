import yaml
import pandas as pd
from tabulate import tabulate
from pathlib import Path
from scoring_model import calculate_weighted_score

DATA_PATH = Path("data/security_comparison.yaml")
WEIGHTS_PATH = Path("data/weights.yaml")
OUTPUT_PATH = Path("output")
OUTPUT_PATH.mkdir(exist_ok=True)

with open(DATA_PATH, "r", encoding="utf-8") as f:
    data = yaml.safe_load(f)

with open(WEIGHTS_PATH, "r", encoding="utf-8") as f:
    weights = yaml.safe_load(f)["weights"]

df = pd.DataFrame(data["messengers"])

# Map non-numeric values to numeric
mapping = {
    True: 3,
    False: 1,
    "Only in Secret Chats": 2,
    "Partial double ratchet": 2,
    "Double Ratchet": 3,
    "Full Double Ratchet": 3,
    "MTProto 2.0": 2,
    "Signal Protocol": 3,
    "Proprietary protocol (inspired by Signal)": 2,
    "E2EE (default)": 3,
    "End-to-end encryption": 3,
}

for col in df.columns:
    df[col] = df[col].map(mapping).fillna(df[col])  

score_columns = list(weights.keys())
df[score_columns] = df[score_columns].apply(pd.to_numeric, errors="coerce")

# Unweighted total
df["total_score"] = df[score_columns].sum(axis=1)

# Weighted score
weighted_df = calculate_weighted_score(df.copy(), weights)

# Save CSVs
df.to_csv(OUTPUT_PATH / "ranking_unweighted.csv", index=False)
weighted_df.to_csv(OUTPUT_PATH / "ranking_weighted.csv", index=False)

print("\n Unweighted Security Ranking \n")
print(tabulate(df.sort_values("total_score", ascending=False),
               headers="keys", tablefmt="grid", showindex=False))

print("\n Weighted Security Ranking \n")
print(tabulate(weighted_df,
               headers="keys", tablefmt="grid", showindex=False))
