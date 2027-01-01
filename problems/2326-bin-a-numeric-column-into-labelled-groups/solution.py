import pandas as pd


def count_by_band(df, edges, labels):

    counts = []
    intervals = list(zip(edges, edges[1:]))

    for i in range(len(labels)):

        lower = edges[i]
        upper = edges[i+1]

        mask = df["age"].between(
            lower, upper, inclusive="left"
        )

        count = mask.sum()

        counts.append(count)

    return pd.DataFrame({
        "band": labels,
        "count": counts
    })
