def solution(keymap, targets):
    alpha={}
    ans=[]
    for key in keymap:
        for i, x in enumerate(key,1):
            if x not in alpha:
                alpha[x]=i
            else:
                if i<alpha[x]:
                    alpha[x]=i
    for target in targets:
        temp=0
        for t in target:
            if t not in alpha:
                ans.append(-1)
                break
            temp+=alpha[t]
        else:
            ans.append(temp)
    return ans
