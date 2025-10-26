import sys
input=sys.stdin.readline
n=int(input().strip())
tt=[]
for _ in range(n):
    s,e=map(int,input().split())
    tt.append((s,e))
tt.sort(key=lambda x: x[1])

s,e=-1,-1
cnt=0
for i in range(n):
    cs,ce=tt[i]
    if e<=cs:
        s,e=cs,ce
        cnt+=1
    elif e>cs:
        continue
print(cnt)
