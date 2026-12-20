import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    a=np.array(a,dtype=np.float32)
    b=np.array(b,dtype=np.float32)
    denom=(np.linalg.norm(a,ord=2)*(np.linalg.norm(b,ord=2))) 
    dot=(a@b)
    return dot/denom if denom else 0.0
