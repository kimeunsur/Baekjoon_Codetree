def solution(x):
    n=x
    sum=0
    while n>=10:
        sum+=(n%10)
        n//=10
    sum+=n
    if x%sum==0:
        return True
    return False
