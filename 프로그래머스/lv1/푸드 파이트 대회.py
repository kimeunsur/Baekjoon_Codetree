def solution(food):
    ans=''
    for i,x in enumerate(food):
        if x<=1:
            continue
        else:
            ans+=str(i)*(x//2)
    
    ans=ans+'0'+ans[::-1]
    return ans
