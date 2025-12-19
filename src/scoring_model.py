import pandas as pd

def calculate_weighted_score(df: pd.DataFrame, weights: dict) -> pd.DataFrame:
    """
    Calculate weighted security score for messengers.
    """
    score = 0
    for criterion, weight in weights.items():
        score += df[criterion] * weight

    df["weighted_score"] = score
    return df.sort_values(by="weighted_score", ascending=False)
