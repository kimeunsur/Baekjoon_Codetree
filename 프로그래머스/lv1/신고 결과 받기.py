def solution(id_list, report, k):
    s=set()
    for re in report:
        id_, rep = re.split(" ")
        s.add((id_,rep))
    name={}
    for i in id_list:
        name[i]=[]
    count=[0]*len(id_list)
    for id_, rep in s:
        name[id_].append(rep)
        count[id_list.index(rep)]+=1
    print(count)
    maximer=[]
    for i,c in enumerate(count):
        if c>=k:
            maximer.append(id_list[i])
    print(maximer)
    ans=[]
    for val in name.values():
        ans.append(sum(x in maximer for x in val))
    return ans
