import numpy as np
from collections import Counter

def descriptive_statistics(data: list | np.ndarray) -> dict:
    arr = np.array(data, dtype=float)
    sorted_data = np.sort(arr)

    counts = Counter(arr)
    max_frequency = max(counts.values())
    mode = int(min(x for x, count in counts.items() if count == max_frequency))

    q25 = float(np.percentile(arr, 25))
    q50 = float(np.percentile(arr, 50))
    q75 = float(np.percentile(arr, 75))

    variance = float(np.var(arr))

    return {
        "mean": float(np.mean(arr)),
        "median": float(np.median(arr)),
        "mode": mode,
        "variance": variance,
        "standard_deviation": float(np.sqrt(variance)),
        "25th_percentile": q25,
        "50th_percentile": q50,
        "75th_percentile": q75,
        "interquartile_range": float(q75 - q25)
    }
    pass