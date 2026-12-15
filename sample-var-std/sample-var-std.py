import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    n = len(x)
    y = np.mean(x)
    sq_num_diff = 0
    
    for i in range(len(x)):
        sq_num_diff += (x[i]-y)**2
    v = sq_num_diff/(n-1)
    s = np.sqrt(sq_num_diff/(n-1))
    
    answer = {"variance":v,"standard_deviation":s}
    return answer
    pass