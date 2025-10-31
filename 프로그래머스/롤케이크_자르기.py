from collections import Counter
def solution(topping):
    tn=set(topping)
    right=Counter(topping)
    left=set()
    ans=0
    for i in range(len(topping)):
        a=topping[i]
        left.add(a)
        right[a]-=1
        if right[a]==0:
            del right[a]
        if len(left)==len(right):
            ans+=1
    return ans
