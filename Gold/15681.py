import sys
input=sys.stdin.readline
n,r,q=map(int,input().split())
graph=[[] for _ in range(n+1)]
for _ in range(n-1):
    a,b=map(int,input().split())
    graph[a].append(b)
    graph[b].append(a)
queries=[int(input().strip()) for _ in range(q)]

order=[]
size=[1]*(n+1)
st=[r]
parent=[0]*(n+1)
parent[r]=-1
while st:
    x=st.pop()
    order.append(x)
    for y in graph[x]:
        if y!=parent[x]:
            st.append(y)
            parent[y]=x
for y in reversed(order):
    if r!=y:
            size[parent[y]]+=size[y]
for q in queries:
    print(size[q])
