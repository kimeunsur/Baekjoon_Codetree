def solution(n, number):
    dp=[set() for _ in range(9)]
    dp[1].add(n)
    if number==n:
        return 1
    for i in range(2,9):
        dp[i].add(int(str(n)*i))
        for j in range(1,i):
            A,B=dp[j],dp[i-j]
            for a in A:
                for b in B:
                    dp[i].add(a+b)
                    dp[i].add(a-b)
                    dp[i].add(a*b)
                    if b!=0:
                        dp[i].add(a//b)
                    dp[i].add(b-a)
                    if a!=0:
                        dp[i].add(b//a)
        if number in dp[i]:
            return i
        
    return -1
