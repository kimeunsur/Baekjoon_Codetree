import sys
from collections import deque
input=sys.stdin.readline
m,n=map(int,input().split())
box=[list(map(int,input().split())) for _ in range(n)]

dxy=[(-1,0),(1,0),(0,1),(0,-1)]
def in_range(x,y):
    return 0<=x<n and 0<=y<m
zero=0
q=deque([])
for i in range(n):
    for j in range(m):
        if box[i][j]==1:
            q.append((i,j))
        elif box[i][j]==0:
            zero+=1
day=0
while True:
    nq=deque([])
    while q:
        x,y=q.popleft()
        for dx,dy in dxy:
            nx,ny=x+dx,y+dy
            if in_range(nx,ny) and box[nx][ny]==0:
                box[nx][ny]=1
                nq.append((nx,ny))
                zero-=1
    q=nq
    if q:
        day+=1
    if zero==0:
        break
    if zero!=0 and not q:
        day=-1
        break
print(day)
