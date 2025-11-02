import heapq
def solution(scoville, K):
    pq=[]
    cnt=0
    for s in scoville:
        heapq.heappush(pq,s)
    while True:
        if len(pq)<=1:
            break
        a=heapq.heappop(pq)
        if a>=K:
            break
        b=heapq.heappop(pq)
        heapq.heappush(pq,a+2*b)
        cnt+=1
    return cnt if pq[0]>=K else -1
