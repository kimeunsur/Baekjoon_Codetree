def solution(s):
    first_char=s[0]
    first_cnt, other_cnt = 0,0
    ans=0
    for i, char in enumerate(s):
        if char==first_char:
            first_cnt+=1
        else:
            other_cnt+=1
        if first_cnt == other_cnt:
            print(first_char, first_cnt, other_cnt)
            ans+=1
            if i+1<len(s):
                first_char=s[i+1]
                first_cnt, other_cnt = 0,0
    if first_cnt!=other_cnt:
        ans+=1
    return ans
