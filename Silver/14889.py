import sys
from itertools import combinations
input=sys.stdin.readline
n=int(input().strip())
board=[list(map(int,input().split())) for _ in range (n)]
total=sum(sum(row) for row in board)
idx=[i for i in range(1,n+1)]

def score(a):
    s=0
    for i,j in combinations(a,2):
        s+=board[i-1][j-1]+board[j-1][i-1]
    return s

predict=[]
ans=float('inf')
for a_sub in combinations(idx[1:], n//2-1):
    a=(1,)+a_sub
    b=tuple(set(idx)-set(a))
    sa,sb=score(a),score(b)
    diff=abs(sa-sb)
    if diff<ans:
        ans=diff
    if ans==0:
        break
print(ans)
