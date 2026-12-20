import numpy as np

def matrix_determinant(A: list) -> float:
    def convert(a,type):
    	return np.array(a,dtype=type)
    A=convert(A,np.float32)
    return np.linalg.det(A)