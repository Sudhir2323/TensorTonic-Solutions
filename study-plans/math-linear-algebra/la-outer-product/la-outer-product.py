import numpy as np

def outer_product(u: list, v: list) -> np.ndarray:
    def convert(a,type):
    	return np.array(a,dtype=type)
    u,v=convert(u,np.float64),convert(v,np.float64)
    return np.outer(u,v)