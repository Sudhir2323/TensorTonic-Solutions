import numpy as np

def vector_norms(v: list) -> np.ndarray:
    v=np.array(v,dtype=np.float64)
    def linalg(data,order):
        return np.linalg.norm(data,ord=order)
    return [linalg(v,1),linalg(v,2),linalg(v,np.inf)]