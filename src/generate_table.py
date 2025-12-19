import yaml
import pandas as pd
from tabulate import tabulate
from pathlib import Path

DATA_PATH = Path("data/security_comparison.yaml")
OUTPUT_PATH = Path("output")
OUTPUT_PATH.mkdir(exist_ok=True)

with open(DATA_PATH, "r", encoding="utf-8") as f:
    data = yaml.safe_load(f)

df = pd.DataFrame(data["messengers"])

# Formalized criteria
score_map = {
    "e2ee_default": {True: 3, False: 1},
    "open_source": {
        "Fully open-source": 3,
        "Protocol open-source": 2,
        "Client open-source, server closed-source": 2,
        "Closed-source": 1,
    },
    "metadata_collection": {
        "Minimal": 3,
        "Moderate": 2,
        "High": 1,
    },
    "audited": {True: 3, False: 1},
    "forward_secrecy": {
        "Yes": 3,
        "Only in Secret Chats": 2,
        "No": 1,
    }
}

# Scores
for column, mapping in score_map.items():
    df[column + "_score"] = df[column].map(mapping)

score_columns = [col for col in df.columns if col.endswith("_score")]
df["total_score"] = df[score_columns].sum(axis=1)

df = df.sort_values(by="total_score", ascending=False)

# Save
csv_path = OUTPUT_PATH / "messengers_comparison.csv"
df.to_csv(csv_path, index=False)

print("\n Comparative Security Analysis of Messengers \n")
print(
    tabulate(
        df[["name"] + score_columns + ["total_score"]],
        headers="keys",
        tablefmt="fancy_grid",
        showindex=False
    )
)

print(f"\nCSV saved to: {csv_path.resolve()}")
