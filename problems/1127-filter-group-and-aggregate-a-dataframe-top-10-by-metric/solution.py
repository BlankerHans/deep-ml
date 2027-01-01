import pandas as pd

def solution(df):
    
    df_copy = df.copy()
    df_copy = df_copy.query("status == 'completed'")
    
    out = df_copy.groupby("region", as_index=False).sum()

    return out[["region", "amount"]].sort_values("amount", ascending=False).head(10)