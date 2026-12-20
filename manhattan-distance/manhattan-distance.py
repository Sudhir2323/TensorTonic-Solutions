import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    summation=0
    for i in range(0,len(x)):
        summation+=abs(x[i]-y[i])
    return summation