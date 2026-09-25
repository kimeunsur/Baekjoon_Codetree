def solution(n):
    cnt=0
    total=0
    left =1
    for right in range(1,n+1):
        total+=right
        while total>n:
            total-=left
            left+=1
        if total==n:
            cnt+=1
    return cnt
  
