import pandas as pd
import numpy as np


def add_order_columns(df, country_names):
    """Return a copy of df with the columns total, size and country added."""
    
    df_copy = df.copy()

    df_copy["total"] = df_copy["quantity"] * df_copy["unit_price"]

    df_copy["size"] = np.where(df_copy["total"] >= 100, "large", "small")


    df_copy["country"] = df_copy["country_code"].map(country_names).fillna("Other")

    return df_copy


