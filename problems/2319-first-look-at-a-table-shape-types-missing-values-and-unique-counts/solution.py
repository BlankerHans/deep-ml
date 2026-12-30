import pandas as pd

def first_look(df):
    """Return (shape, summary) where summary has one row per column of df."""
    shape = df.shape

    summary = pd.DataFrame(columns=['column', 'dtype', 'missing', 'unique'])

    for col in df.columns:
        
        dtype = str(df[col].dtypes)
        missings = df[col].isna().sum()
        uniques = df[col].nunique()

        summary.loc[len(summary)] = [
            col, dtype, missings, uniques
        ]

    return (shape, summary)
            
