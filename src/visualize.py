import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path

CSV_PATH = Path("output/messengers_comparison.csv")
OUTPUT_PATH = Path("output/security_scores_heatmap.png")

df = pd.read_csv(CSV_PATH)

score_columns = [
    "e2ee_default_score",
    "open_source_score",
    "metadata_collection_score",
    "audited_score",
    "forward_secrecy_score",
]

heatmap_df = df[["name"] + score_columns].set_index("name")

# Rename columns
heatmap_df.rename(
    columns={
        "e2ee_default_score": "E2EE by default",
        "open_source_score": "Open-source level",
        "metadata_collection_score": "Metadata protection",
        "audited_score": "Independent audit",
        "forward_secrecy_score": "Forward secrecy",
    },
    inplace=True,
)

plt.figure(figsize=(10, 6))
sns.heatmap(
    heatmap_df,
    annot=True,
    cmap="Greens",
    vmin=1,
    vmax=3,
    linewidths=0.5,
    cbar_kws={"label": "Security score (1-3)"},
)

plt.title("Comparative Security Assessment of Popular Messengers")
plt.ylabel("Messenger")
plt.xlabel("Security Criteria")
plt.tight_layout()

OUTPUT_PATH.parent.mkdir(exist_ok=True)
plt.savefig(OUTPUT_PATH, dpi=300)
plt.show()

print(f"Heatmap saved to: {OUTPUT_PATH.resolve()}")
