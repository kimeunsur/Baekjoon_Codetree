from collections import deque
def solution(board):
    si,sj=0,0
    fi,fj=0,0
    n,m=len(board),len(board[0])
    for i in range(n):
        for j in range(m):
            if board[i][j]=='R':
                si, sj= i, j
            elif board[i][j]=='G':
                fi,fj=i,j

    q=deque([(si,sj,0)])
    visited={(si,sj)}
    dxy=((0,1),(1,0),(-1,0),(0,-1))
    while q:
        cx,cy,cnt=q.popleft()
        if cx==fi and cy==fj:
            return cnt
        for dx, dy in dxy:
            nx, ny = cx,cy
            while 0<=nx+dx<n and 0<=ny+dy<m and board[nx+dx][ny+dy]!='D':
                nx+=dx
                ny+=dy
            if (nx,ny) not in visited:
                visited.add((nx,ny))
                q.append((nx,ny,cnt+1))
    return -1
