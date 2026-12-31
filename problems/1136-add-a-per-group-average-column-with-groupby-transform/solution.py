import pandas as pd

def solution(df):
    
    df_copy = df.copy()
    df_copy["group_avg"] = df_copy.groupby("group").transform('mean')

    return df_copy