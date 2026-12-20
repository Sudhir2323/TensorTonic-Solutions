import numpy as np

def projection_matrix(A: list) -> np.ndarray:
    A = np.asarray(A, dtype=np.float64)

    gram = A.T @ A
    X = np.linalg.solve(gram, A.T)
    P = A @ X

    return P