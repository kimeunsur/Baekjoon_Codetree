def solution(k, dungeons):
    dungeons.sort(key= lambda x:(x[0],x[1]))
    stack=[]
    visited=[False]*len(dungeons)
    stack.append((k,0,visited.copy()))
    m=0
    while stack:
        cur, cnt, visited = stack.pop()
        m=max(cnt,m)
        for i, dungeon in enumerate(dungeons):
            state, minus = dungeon
            if visited[i]:
                continue
            if cur>=state:
                visited[i]=True
                stack.append((cur-minus,cnt+1,visited.copy()))
                visited[i]=False
                continue
            else:
                continue
        if sum(visited)==len(dungeons):
            return cnt
    return m
        
