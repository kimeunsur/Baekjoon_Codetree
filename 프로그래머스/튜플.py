def solution(s):
    s=s[2:-2]
    parts=s.split("},{")
    sets=[list(map(int,p.split(','))) for p in parts]
    sets.sort(key=len)
    seen=set()
    ans=[]
    for group in sets:
        for num in group:
            if num not in seen:
                ans.append(num)
                seen.add(num)
    return ans
