import pandas as pd


def select_orders(df, countries, low, high):
    """Return order_id, country, amount for the orders that pass the rule."""
    
    return df.loc[df["country"].isin(countries) & (df["amount"].between(low, high) | df["vip"]), ["order_id", "country", "amount"]]
    
