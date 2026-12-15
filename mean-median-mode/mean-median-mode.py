from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    mean = float(np.mean(x))
    median = float(np.median(x))
    mode = Counter(x).most_common(1)[0][0]
    answer  = {"mean":mean,"median":median,"mode":mode}
    return answer
    pass