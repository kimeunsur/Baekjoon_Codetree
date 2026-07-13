def solution(a, b, n):
    exchange=0
    ans=0
    while n>=a:
        exchange=n//a
        ans+=(n//a)*b
        n=n-exchange*a+exchange*b
    return ans
