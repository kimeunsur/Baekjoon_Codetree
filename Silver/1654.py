import sys
input=sys.stdin.readline
k,n=map(int,input().split())
xs=[int(input().strip()) for _ in range(k)]
left=1
right=max(xs)
while left<=right:
    mid=(left+right)//2
    cnt=0
    possible=False
    for s in xs:
        cnt+=s//mid
        if cnt>=n:
            possible=True
    if possible:
        left=mid+1
    else:
        right=mid-1
print(right)
