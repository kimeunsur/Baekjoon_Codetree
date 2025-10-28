def solution(n,a,b):
    cnt=1
    while True:
        na,nb=(a+1)//2, (b+1)//2
        if na==nb:
            break
        a,b=na,nb
        cnt+=1
    return cnt
