def solution(today, terms, privacies):
    def change_time(date,k):
        y,m,d=map(int,date.split('.'))
        return y*12*28+m*28+d+k*28
    to_day=change_time(today,0)
    t={}
    for term in terms:
        a,b=term.split()
        t[a]=b
    ans=[]
    for i,p in enumerate(privacies):
        period,alpha=p.split()
        if to_day>=change_time(period,int(t[alpha])):
            ans.append(i+1)
    return ans
