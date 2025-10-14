import sys, heapq
input=sys.stdin.readline
t=int(input().strip())
result=[]
for _ in range(t):
    left,right,ans=[],[],[]
    m=int(input().strip())
    l=[]
    while len(l)<m:
        l.extend(map(int,input().split()))
        
    for idx,num in enumerate(l):
        if len(left)==len(right):
            heapq.heappush(left,-num)
        else:
            heapq.heappush(right,num)
        if right and (-left[0]>right[0]):
            lt=-heapq.heappop(left)
            rt=heapq.heappop(right)
            heapq.heappush(left,-rt)
            heapq.heappush(right,lt)
        
        if idx%2==0:
            ans.append(-left[0])
    result.append(m//2+1)
    for i in range(0,len(ans),10):
        result.append(" ".join(map(str,ans[i:i+10])))
for r in result:
    print(r)
