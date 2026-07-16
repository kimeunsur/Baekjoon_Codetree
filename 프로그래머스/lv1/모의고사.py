def solution(answers):
    ans=[0,0,0]
    supo=[[1, 2, 3, 4, 5],
          [2, 1, 2, 3, 2, 4, 2, 5],
          [3, 3, 1, 1, 2, 2, 4, 4, 5, 5]
         ]
    for i, x in enumerate(answers):
        if x==supo[0][i%5]:
            ans[0]+=1
        if x==supo[1][i%8]:
            ans[1]+=1
        if x==supo[2][i%10]:
            ans[2]+=1
    res=[]
    m=max(ans)
    return [ i for i, x in enumerate(ans,1) if x==m ]
