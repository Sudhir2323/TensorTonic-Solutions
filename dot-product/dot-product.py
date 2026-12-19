import numpy as np

def dot_product(x: list, y: list) -> float:
    x=np.array(x,dtype=np.float32)
    y=np.array(y,dtype=np.float32)
    return x@y
    # Write code here
