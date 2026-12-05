import numpy as np
def empirical_pmf(samples):
    if not len(samples):
        return []
    values,count=np.unique(samples,return_counts=True)
    prob=count/len(samples)
    return list(zip(values,prob))

    pass