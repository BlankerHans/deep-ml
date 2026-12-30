import numpy as np

def grouped_cv(values, groups):
    """Return {group: bias-corrected coefficient of variation or None}."""
    
    if not values:
        return {}
    elif not groups:
        return {}
    
    values = np.asarray(values)
    groups = np.asarray(groups)
    n_groups = len(np.unique(groups))

    mapping = {}
    for group in np.unique(groups):
        group_values = values[groups == group]
        group_mean = group_values.mean()
        n = len(group_values)
        
        if group_mean == 0 or n < 2:
            mapping[group] = None
            continue

        s = np.std(group_values, ddof=1)
        
        cv = (1+ 1/(4*n)) * (s/np.abs(group_mean))
        
        mapping[group] = cv
    
    return mapping


