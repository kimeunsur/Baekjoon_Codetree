def solution(N):
    # dp=[0]*(N+1)
    # dp[1]=1
    # for i in range(2,N+1):
    #     if i%2==0:
    #         dp[i]=min(dp[int(i//2)],dp[i-1]+1)
    #     else:
    #         dp[i]=dp[i-1]+1
    # return dp[N]
    cnt=1
    while N>2:
        if N%2==0:
            N//=2
        else:
            cnt+=1
            N-=1
    return cnt
