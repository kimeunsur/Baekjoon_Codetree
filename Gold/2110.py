import sys
input=sys.stdin.readline
n,c=map(int,input().split())
xs=[]
for i in range(n):
    x=int(input().strip())
    xs.append(x)
xs.sort()
left=1
right=xs[n-1]-xs[0]
while left<=right:
    mid=(left+right)//2
    cnt=1
    last=xs[0]
    possible=False
    for i in range(1,n):
        if xs[i]-last>=mid:
            cnt+=1
            last=xs[i]
            if cnt>=c:
                possible=True
                break
    if possible:
        left=mid+1
    else:
        right=mid-1
print(right)
