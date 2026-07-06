import math
def solution(left, right):
    sum=0
    for i in range(left,right+1):
        root=math.isqrt(i)
        if root*root==i:
            sum-=i
        else:
            sum+=i
    return sum
