def typical_person(salaries):
    if len(salaries)==5:
        a=sorted(salaries)
        return a[2]
    elif len(salaries)%2==0:
        b=sorted(salaries)
        return (b[1]+b[2])/2
