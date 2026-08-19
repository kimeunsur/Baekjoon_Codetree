def solution(data, ext, val_ext, sort_by):
    a={'code':0, 'date':1, 'maximum':2, 'remain':3}
    ext_num=a[ext]
    sort_num=a[sort_by] #인덱스 뽑아옴
    l=[]
    for d in data:
        if d[ext_num]<val_ext:
            l.append(d)
    return sorted(l, key=lambda x: x[sort_num])
    
