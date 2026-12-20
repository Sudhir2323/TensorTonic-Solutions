import numpy as np

def matrix_trace(A: list) -> float:
    summation=0
    for i in range(0,len(A)):
        for j in range(0,len(A[i])):
            if i==j:
                summation+=A[i][j]
                break
    return float(summation)