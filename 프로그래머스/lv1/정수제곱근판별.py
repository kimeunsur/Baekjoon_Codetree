import math
def is_square(n):
    root=math.isqrt(n)
    return root*root==n

def solution(n):
    if is_square(n):
        root=math.isqrt(n)
        return (root+1)*(root+1)
    else:
        return -1
