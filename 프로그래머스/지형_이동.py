import heapq
def solution(land, height):
    n=len(land)
    dxy=[(-1,0),(1,0),(0,1),(0,-1)]
    def in_range(x,y):
        return 0<=x<n and 0<=y<n
    pq=[]
    heapq.heappush(pq,(0,0,0))
    visited=[[False]*n for _ in range(n)]
    ans=0
    while pq:
        cost,x,y=heapq.heappop(pq)
        if visited[x][y]:
            continue
        visited[x][y]=True
        ans+=cost
        for dx,dy in dxy:
            nx,ny=x+dx,y+dy
            if in_range(nx,ny) and not visited[nx][ny]:
                diff=abs(land[nx][ny]-land[x][y])
                ncost=diff if diff>height else 0
                heapq.heappush(pq,(ncost,nx,ny))
    return ans
