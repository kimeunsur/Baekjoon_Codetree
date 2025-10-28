from collections import deque
def solution(maps):
    r,c=len(maps),len(maps[0])
    dxy=[(0,-1),(0,1),(1,0),(-1,0)]
    def in_range(x,y):
        return 0<=x<r and 0<=y<c
    def find_shortest(sx,sy,fx,fy):
        q=deque([])
        q.append((sx,sy,0))
        visited=[[False]*c for _ in range(r)]
        visited[sx][sy]=True
        while q:
            cx,cy,cnt=q.popleft()
            visited[cx][cy]=True
            if (cx,cy)==(fx,fy):
                return cnt
            for dx,dy in dxy:
                nx,ny=cx+dx,cy+dy
                if in_range(nx,ny) and not visited[nx][ny] and maps[nx][ny]!='X':
                    visited[nx][ny]=True
                    q.append((nx,ny,cnt+1))
    sx,sy,lx,ly,ex,ey=0,0,0,0,0,0
    for i in range(r):
        for j in range(c):
            if maps[i][j]=='S':
                sx,sy=i,j
            elif maps[i][j]=='E':
                ex,ey=i,j
            elif maps[i][j]=='L':
                lx,ly=i,j
    t=0
    t1=find_shortest(sx,sy,lx,ly)
    t2=find_shortest(lx,ly,ex,ey)
    if t1 is None:
        return -1
    if t2 is None:
        return -1
    return t1+t2
