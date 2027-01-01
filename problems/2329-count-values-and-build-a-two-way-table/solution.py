# Cell 1
import pandas as pd


def count_plans(df):
    """Return (counts per plan, share per plan, plan-by-channel count table)."""
    df_copy = df.copy()
    counts = df_copy["plan"].value_counts()
    shares = df["plan"].value_counts(normalize=True)
    table = pd.crosstab(df["plan"], df["channel"])
    
    return (counts, shares, table)