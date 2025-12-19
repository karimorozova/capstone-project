import yaml
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path

DATA_PATH = Path("data/security_comparison.yaml")
OUTPUT_PATH = Path("output/security_heatmap.png")

with open(DATA_PATH, "r", encoding="utf-8") as f:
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

plt.figure(figsize=(12, 6))
sns.heatmap(df_numeric, annot=df, fmt="", cmap="Greens", cbar_kws={"label": "Security Score"})
plt.title("Security Criteria Heatmap")
plt.tight_layout()
plt.savefig(OUTPUT_PATH)
plt.show()

print(f"Heatmap saved to: {OUTPUT_PATH.resolve()}")
