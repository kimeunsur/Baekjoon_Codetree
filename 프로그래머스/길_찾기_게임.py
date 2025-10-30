import sys
sys.setrecursionlimit(10**6)
def insert(tree,node,root_idx,nodeidx):
    nx=node[0]
    cur=root_idx
    while True:
        cx=nodeidx[cur][0]
        l,r=tree.get(cur,(None,None))
        if nx<cx:
            if l is None:
                tree[cur]=(node[2],r)
                tree.setdefault(node[2],(None,None))
                break
            else:
                cur=l
        else:
            if r is None:
                tree[cur]=(l,node[2])
                tree.setdefault(node[2],(None,None))
                break
            else:
                cur=r  
def preorder(tree, idx, out):
    if idx is None:
        return
    l,r=tree.get(idx,(None,None))
    out.append(idx)
    preorder(tree,l,out)
    preorder(tree,r,out)
def postorder(tree,idx,out):
    if idx is None:
        return
    l,r=tree.get(idx,(None,None))
    postorder(tree,l,out)
    postorder(tree,r,out)
    out.append(idx)
def solution(nodeinfo):
    if not nodeinfo:  # ← 안전장치(빈 입력)
        return [[], []]
    nodes=[(x,y,i+1) for i,(x,y) in enumerate(nodeinfo)]
    nodes.sort(key=lambda x:(-x[1],x[0]))
    nodeidx=dict((t[2],t) for t in nodes)
    root_idx=nodes[0][2]
    tree={}
    tree.setdefault(root_idx,(None,None))
    for node in nodes[1:]:
        insert(tree,node,root_idx,nodeidx)
    pre,post=[],[]
    preorder(tree,root_idx,pre)
    postorder(tree,root_idx,post)
    return [pre,post]
