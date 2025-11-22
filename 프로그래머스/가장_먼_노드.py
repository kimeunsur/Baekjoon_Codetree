from collections import deque
def solution(n, edge):
    graph=[[] for _ in range(n+1)]
    for a,b in edge:
        graph[a].append(b)
        graph[b].append(a)
    trace=[0]*(n+1)
    visited=[False]*(n+1)
    visited[0]=True
    visited[1]=True
    q=deque([])
    q.append(1)
    cnt=1
    while q:
        i=q.popleft()
        for g in graph[i]:
            if not visited[g]:
                visited[g]=True
                trace[g]=trace[i]+1
                q.append(g)
    result=0
    t=max(trace)
    for i in trace:
        if i==t:
            result+=1
    return result
