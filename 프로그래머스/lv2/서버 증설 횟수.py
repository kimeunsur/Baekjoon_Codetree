def solution(players, m, k):
    server = [0]*24
    ans=0
    for i, play in enumerate(players):
        n=play//m
        if server[i]<n:
            left=n-server[i]
            ans+=left
            for j in range(i,min(24,i+k)):
                server[j]+=left
    return ans
