import numpy as np
def softsign(x: float) -> float:
    result=x/(1+np.abs(x))
    return round(result, 4)