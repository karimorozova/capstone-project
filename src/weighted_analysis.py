import pandas as pd
from tabulate import tabulate

df = pd.read_csv("output/messengers_comparison.csv")

criteria = [
    "e2ee_default_score",
    "open_source_score",
    "metadata_collection_score",
    "audited_score",
    "forward_secrecy_score",
]

# Weight scenarios
weight_scenarios = {
    "Equal weights": {
        "e2ee_default_score": 1,
        "open_source_score": 1,
        "metadata_collection_score": 1,
        "audited_score": 1,
        "forward_secrecy_score": 1,
    },
    "Crypto-focused": {
        "e2ee_default_score": 3,
        "open_source_score": 1,
        "metadata_collection_score": 1,
        "audited_score": 1,
        "forward_secrecy_score": 3,
    },
    "Privacy-focused": {
        "e2ee_default_score": 2,
        "open_source_score": 1,
        "metadata_collection_score": 3,
        "audited_score": 2,
        "forward_secrecy_score": 1,
    },
}

results = []

for scenario, weights in weight_scenarios.items():
    df_copy = df.copy()
    df_copy["weighted_score"] = sum(
        df_copy[c] * w for c, w in weights.items()
    )
    df_copy["scenario"] = scenario
    results.append(df_copy[["name", "weighted_score", "scenario"]])

final_df = pd.concat(results)

# Sort for readability
final_df = final_df.sort_values(
    by=["scenario", "weighted_score"],
    ascending=[True, False]
)

print("\n Weighted Security Analysis \n")
print(tabulate(final_df, headers="keys", tablefmt="grid", showindex=False))
