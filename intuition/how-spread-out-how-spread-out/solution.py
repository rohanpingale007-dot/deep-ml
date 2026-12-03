def spread(values):
    if len(values) == 0:
        return 0

    a = sorted(values)
    n = len(a)

    if n % 2 != 0:
        centre = a[n // 2]
    else:
        centre = (a[n // 2 - 1] + a[n // 2]) / 2

    total = 0

    for i in values:
        total += (centre - i) ** 2

    return (total / n) ** 0.5