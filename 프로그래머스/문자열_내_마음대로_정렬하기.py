def solution(strings, n):
    s=[]
    for i,string in enumerate(strings):
        s.append((string[n],string,i))
    s.sort(key=lambda x:(x[0],x[1]))
    ans=[]
    for c,word,i in s:
        ans.append(strings[i])
    return ans
