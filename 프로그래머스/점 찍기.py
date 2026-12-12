from math import isqrt
def solution(k, d):
    ans=0
    for i in range(d+1):
        num = i*k
        if num > d:
            break
        max_y = isqrt(d*d - num*num)
        ans+=max_y//k +1
    return ans
