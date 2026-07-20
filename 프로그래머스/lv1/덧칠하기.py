def solution(n, m, section):
    wall=[0]*n
    for s in section:
        wall[s-1]=1
    point=0
    count=0
    while point<n:
        if wall[point]==1:
            count+=1
            for i in range(m):
                if point+i<n:
                    wall[point+i]=0
            point+=m
        else:
            point+=1
    return count
