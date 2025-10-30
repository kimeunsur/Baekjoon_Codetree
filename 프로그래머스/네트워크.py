def solution(n, computers):
    def find(x):
        root=x
        while root!=parent[root]:
            root=parent[root]
        while root!=x:
            p=parent[x]
            parent[x]=root
            x=p
        return root
    def union(a,b):
        pa,pb=find(a),find(b)
        if pa<pb:
            parent[pb]=pa
        elif pb<pa:
            parent[pa]=pb
    parent=[i for i in range(n)]
    for i in range(n):
        for j in range(n):
            if computers[i][j]==1:
                union(i,j)
    for i in range(n):
        find(i)
    return len(set(parent))
