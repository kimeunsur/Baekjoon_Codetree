import sys
from itertools import combinations
from collections import deque

input=sys.stdin.readline
n,m=map(int,input().split())
board=[list(map(int,input().split())) for _ in range(n)]
virus=[]
idx=[]
ans=-1

dxy=[(-1,0),(1,0),(0,1),(0,-1)]
def in_range(x,y):
    return 0<=x<n and 0<=y<m

def bfs(b):
    q=deque(virus)
    visited=[[False]*m for _ in range(n)]
    while q:
        x,y=q.popleft()
        visited[x][y]=True
        for dx,dy in dxy:
            nx,ny=x+dx,y+dy
            if in_range(nx,ny) and b[nx][ny]==0 and not visited[nx][ny]:
                q.append((nx,ny))
                visited[nx][ny]=True
                b[nx][ny]=2
    result=sum(row.count(0) for row in b)
    return result

for i in range(n):
    for j in range(m):
        if board[i][j]==2:
            virus.append((i,j))
        elif board[i][j]==0:
            idx.append((i,j))
            
for pairs in combinations(idx,3):
    new_board=[row[:] for row in board]
    for i,j in pairs:
        new_board[i][j]=1
    cnt=bfs(new_board)
    if cnt>ans:
        ans=cnt
print(ans)
