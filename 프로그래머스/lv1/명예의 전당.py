def solution(k, score):
    ans=[]
    l=[]
    for s in score:
        l.append(s)
        if len(l)<=k:
            ans.append(sorted(l)[0])
        else:
            ans.append(sorted(l,reverse=True)[k-1])
    return ans
        
