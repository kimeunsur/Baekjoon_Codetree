from collections import deque
def solution(n, computers):
    visited=[False]*n
    cnt=0
    for i in range(n):
        if not visited[i]:
            cnt+=1
            q=deque([i])
            while q:
                x=q.popleft()
                visited[x]=True
                for j in computers[x]:
                    if j==1 and not visited[j]:
                        visited[j]=True
                        q.append(j)
    return cnt
                
            
                
                
