def dice_statistics(n: int) -> tuple[float, float]:
    mean=(n+1)/2
    variance=(n**2-1)/12
    hello=[]
    hello.append(mean)
    hello.append(variance)
    reuslt=tuple(hello)
    return reuslt