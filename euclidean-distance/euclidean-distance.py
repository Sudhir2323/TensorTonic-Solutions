import numpy as np
import math

def euclidean_distance(x: list, y: list) -> float:
    summation=0
    for i in range(0,len(x)):
        summation+=(x[i]-y[i])**2
    return float(math.sqrt(summation))        