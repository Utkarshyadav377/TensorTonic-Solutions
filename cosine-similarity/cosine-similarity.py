import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    a = np.asarray(a, dtype = float)
    b = np.asarray(b, dtype = float)
    num = float(np.dot(a, b))
    den = float(np.linalg.norm(a)) * float(np.linalg.norm(b))
    if(num == 0):
        return 0
    return float(num / den)
    pass