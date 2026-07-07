def solution(n):
    a=''
    while n>=3:
        a+=str(n%3)
        n//=3
    a+=str(n%3)
    a=a[::-1]
    ans=0
    for i, x in enumerate(a):
        ans+=int(x)*(3**i)
    return ans
