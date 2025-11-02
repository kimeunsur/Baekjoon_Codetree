def solution(n, stations, w):
    pos=1
    cover=2*w+1
    total=0
    for s in stations:
        left=s-w
        if pos<left:
            gap=left-pos
            total+=gap//cover
            if gap%cover:
                total+=1
        pos=s+w+1
    if pos<=n:
        gap=n-pos+1
        total+=gap//cover
        if gap%cover>0:
            total+=1
    return total
