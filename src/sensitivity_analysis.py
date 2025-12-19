import yaml
import pandas as pd

with open("data/security_comparison.yaml", "r", encoding="utf-8") as f:
    data = yaml.safe_load(f)

df = pd.DataFrame(data["messengers"]).set_index("name")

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

df_numeric = df.applymap(lambda x: mapping.get(x, x))
df_numeric = df_numeric.apply(pd.to_numeric, errors="coerce")

# Sensitivity analysis: change weights
weights = {
    "e2ee_default": 2,
    "e2ee_available": 1,
    "ratchet": 3,
    "forward_secrecy": 3,
    "metadata_collection": 2,
}

# Apply weights
df_weighted = df_numeric.copy()
for col, w in weights.items():
    if col in df_weighted.columns:
        df_weighted[col] = df_weighted[col] * w

# Sum total scores
df_weighted["total_score"] = df_weighted.sum(axis=1)
df_weighted = df_weighted.sort_values(by="total_score", ascending=False)

print("\n Sensitivity Analysis (Weighted Scores) \n")
print(df_weighted[["total_score"]])
