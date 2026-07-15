def solution(n, arr1, arr2):
    arr=[]
    for one,two in zip(arr1, arr2):
        ans=''
        one = bin(one)[2:].zfill(n)
        two = bin(two)[2:].zfill(n)
        for o,t in zip(one,two):
            if o=='0' and t=='0':
                ans+=' '
            else:
                ans+='#'
        arr.append(ans)
    return arr
