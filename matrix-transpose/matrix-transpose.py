import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    A=np.array(A,dtype=np.float32)
    result=[]
    for i in range(0,len(A[0])):
        result.append([])
    for i in range(0,len(A)):
        for j in range(0,len(A[i])):
            result[j].append(A[i][j])
    return result
    
    
            
    