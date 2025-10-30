def solution(n, info):
    best_diff=-1
    best_board=[]
    def cal_score(ryan, apeach):
        r,a=0,0
        for i in range(11):
            score=10-i
            if ryan[i]==0 and apeach[i]==0:
                continue
            if ryan[i]>apeach[i]:
                r+=score
            else:
                a+=score
        return r-a
    def dfs(idx,arrows,ryan):
        nonlocal best_board, best_diff
        if idx==11:
            if arrows>0:
                ryan[10]+=arrows
            diff=cal_score(ryan,info)
            if diff>0:
                if diff>best_diff:
                    best_diff=diff
                    best_board=ryan[:]
                elif diff==best_diff:
                    for i in range(10,-1,-1):
                        if ryan[i]>best_board[i]:
                            best_board=ryan[:]
                            break
                        elif ryan[i]<best_board[i]:
                            break
            if arrows>0:
                ryan[10]-=arrows
            return
                
        need=info[idx]+1
        if arrows>=need:
            ryan[idx]=need
            dfs(idx+1,arrows-need,ryan)
            ryan[idx]=0
        dfs(idx+1,arrows,ryan)
    dfs(0,n,[0]*11)
    ans=best_board
    if not best_board:
        best_board.append(-1)
    return best_board
