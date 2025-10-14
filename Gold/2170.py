import sys, heapq
input=sys.stdin.readline
n=int(input().strip())
pair=[list(map(int,input().split())) for _ in range(n)]
pair.sort(key=lambda x: x[0])
q=[]
s,e=-1,-1
total=0
for ps,pe in pair:
    if s==-1:
        s,e=ps,pe
    elif ps<=e and s!=-1:
        e=max(e,pe)
    else:
        total+=(e-s)
        s,e=ps,pe
total+=e-s
print(total)
