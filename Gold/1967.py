import sys
from collections import deque
input=sys.stdin.readline
n=int(input().strip())
graph=[[] for _ in range(n+1)]
for _ in range(n-1):
    a,b,cost=map(int,input().split())
    graph[a].append((b,cost))
    graph[b].append((a,cost))
def farthest(start):
    dist=[-1]*(n+1)
    dist[start]=0
    st=[start]
    while st:
        x=st.pop()
        for y,w in graph[x]:
            if dist[y]==-1:
                dist[y]=dist[x]+w
                st.append(y)
    node=max(range(1,n+1),key=lambda x:dist[x])
    return node,dist[node]
a,_=farthest(1)
b,diameter=farthest(a)
print(diameter)
