import numpy as np

def vector_projection(u: list, v: list) -> np.ndarray:
    u,v=np.array(u,dtype=np.float64),np.array(v,dtype=np.float64)
    proj_u=((np.dot(u,v))/(np.linalg.norm(v,ord=2)**2))*v
    return proj_u