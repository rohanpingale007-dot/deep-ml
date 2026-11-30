import numpy as np

def cosine_similarity(v1, v2):
    v1=np.array(v1)
    v2=np.array(v2)
    num=v1@v2
    deno=np.sqrt(sum(v1**2))*np.sqrt(sum(v2**2))
    answer=num/deno
    return answer
    pass