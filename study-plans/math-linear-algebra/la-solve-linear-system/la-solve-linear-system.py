import numpy as np

def solve_linear_system(A: list, b: list) -> np.ndarray:
    A,b=np.array(A,dtype=np.float32),np.array(b,dtype=np.float64)
    return np.linalg.solve(A,b)