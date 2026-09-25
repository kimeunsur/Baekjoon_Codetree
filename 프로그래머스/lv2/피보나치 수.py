def solution(n):
    a,b=0,1
    for i in range(1,n):
        temp=b
        b=a+b
        a=temp
    return b%1234567
