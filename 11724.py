import sys
input=sys.stdin.readline
n,m=map(int,input().split())
parent=[i for i in range(n+1)]
lines=[map(int,input().split()) for _ in range(m)]

def find(a):
    root=a
    while root!=parent[root]:
        root=parent[root]
    while a!=root:
        p=parent[a]
        parent[a]=root
        a=p
    return root

def union(a,b):
    pa,pb=find(a),find(b)
    if pa<pb:
        parent[pb]=pa
    elif pb<pa:
        parent[pa]=pb

for a,b in lines:
    union(a,b)
for i in range(1,n+1):
    parent[i]=find(i)
print(len(set(parent))-1)
