def solution(friends, gifts):
    idx={}
    for i, fri in enumerate(friends):
        idx[fri]=i
    # 선물 지수 = 준 선물 - 받은 선물
    sent = {name:[0]*len(friends) for name in friends}
    receive = {name:[0]*len(friends) for name in friends}
    for gift in gifts:
        s, r = gift.split(' ')
        sent[s][idx[r]]+=1
        receive[r][idx[s]]+=1
    print(sent)
    print(receive)
    
    present_idx = []
    for s,r in zip(sent.values(),receive.values()):
        present_idx.append(sum(s) - sum(r))
    print(present_idx)
    ans=[0]*len(friends)
    for i in range(len(friends)):
        juingong=friends[i]
        for j in range(i,len(friends)):
            serve=friends[j]
            if sent[juingong][j] > sent[serve][i]:
                ans[idx[juingong]]+=1
            elif sent[juingong][j] < sent[serve][i]:
                ans[idx[serve]]+=1
            else:
                if present_idx[idx[juingong]] > present_idx[idx[serve]]:
                    ans[idx[juingong]]+=1
                elif present_idx[idx[juingong]] < present_idx[idx[serve]]:
                    ans[idx[serve]]+=1
                else:
                    continue
    return max(ans)
