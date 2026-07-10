def solution(array, commands):
    ans=[]
    for i, j, k in commands:
        l=array[i-1:j]
        ans.append(sorted(l)[k-1])
    return ans
