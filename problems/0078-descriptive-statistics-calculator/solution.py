import numpy as np

def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Calculate various descriptive statistics metrics for a given dataset.
    
    Args:
        data: List or numpy array of numerical values
    
    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
    
    data = np.asarray(data)
    mean = data.mean()
    median = np.median(data)
    var = data.var()
    std = np.sqrt(var)

    unique_values, counts = np.unique(data, return_counts=True)
    modus = unique_values[np.argmax(counts)]

    q25, q50, q75 = np.percentile(data, [25, 50, 75])


    return {
        "mean": float(mean),
        "median": float(median),
        "mode": modus,
        "variance": float(var),
        "standard_deviation": float(std),
        "25th_percentile": float(q25),
        "50th_percentile": float(q50),
        "75th_percentile": float(q75),
        "interquartile_range": float(q75 - q25),
    }


