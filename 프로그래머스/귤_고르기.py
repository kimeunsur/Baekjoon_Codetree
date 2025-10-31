from collections import Counter
def solution(k, tangerine):
    c=Counter(tangerine)
    t=[(a,b) for a,b in c.items()]
    t.sort(key=lambda x: -x[1])
    cnt=0
    for a,b in t:
        k-=b
        cnt+=1
        if k<=0:
            break
    return cnt
