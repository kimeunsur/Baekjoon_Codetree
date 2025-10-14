import sys
import heapq
input=sys.stdin.readline
n=int(input().strip())
l=[int(input().strip()) for _ in range(n)]
left,right=[],[]
ans=[]
for num in l:
    if len(right)==len(left):
        heapq.heappush(left,-num)
    else:
        heapq.heappush(right,num)
        
    if right and (-left[0]>right[0]):
        lt=-heapq.heappop(left)
        rt=heapq.heappop(right)
        heapq.heappush(left,-rt)
        heapq.heappush(right,lt)
    ans.append(-left[0])

for a in ans:
    print(a)
