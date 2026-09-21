def solution(s):
    cnt=0
    for paren in s:
        if paren=='(':
            cnt+=1
        else:
            cnt-=1
        if cnt<0:
            return False
    return cnt==0
