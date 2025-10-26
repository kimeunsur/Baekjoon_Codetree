import sys
input=sys.stdin.readline
n,m=map(int,input().split())
l=list(map(int,input().split()))
p,q,cnt=0,0,0
total=0
while True:
    if total>=m:
        if total==m:
            cnt+=1
        total-=l[p]
        p+=1
    elif n==q:
        break
    else:
        total+=l[q]
        q+=1
print(cnt)
