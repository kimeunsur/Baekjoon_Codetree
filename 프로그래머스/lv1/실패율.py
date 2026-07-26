def solution(N, stages):
    s = [0] * (N + 2)

    for stage in stages:
        s[stage] += 1

    ans = []
    print(s[1:N+1])
    players=len(stages)
    for i, x in enumerate(s[1:N+1], 1):
        if players == 0:
            rate = 0
        else:
            rate = x / players

        ans.append([i, rate])
        players -= x
    print(ans)
    return [i for i, x in sorted(ans, key=lambda x: (-x[1], x[0]))]
