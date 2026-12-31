import pandas as pd


def top_products_per_store(df, n):
    """Return each store's n best-selling products, sorted as described."""
    
    
    df_sortiert = df.sort_values(
    by=['store', 'units', 'product'],
    ascending=[True, False, True],
    ignore_index=True)

    return df_sortiert[["store", "product", "units"]].groupby("store").head(n)