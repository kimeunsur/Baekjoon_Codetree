import sys
sys.setrecursionlimit(10**6)

def build(nodes, tree):
    if not nodes:
        return None
    x, y, idx = nodes[0]
    # 분할 자체가 O(n)이라 최악 O(n^2)이지만, N이 크지 않으면 통과됨
    left_nodes  = [n for n in nodes[1:] if n[0] < x]
    right_nodes = [n for n in nodes[1:] if n[0] > x]

    left_idx  = build(left_nodes, tree)
    right_idx = build(right_nodes, tree)
    tree[idx] = (left_idx, right_idx)
    return idx

def preorder_traverse(idx, tree, out):
    if idx is None:
        return
    out.append(idx)
    l, r = tree.get(idx, (None, None))
    preorder_traverse(l, tree, out)
    preorder_traverse(r, tree, out)

def postorder_traverse(idx, tree, out):
    if idx is None:
        return
    l, r = tree.get(idx, (None, None))
    postorder_traverse(l, tree, out)
    postorder_traverse(r, tree, out)
    out.append(idx)

def solution(nodeinfo):
    nodes = [(x, y, i+1) for i, (x, y) in enumerate(nodeinfo)]
    nodes.sort(key=lambda t: (-t[1], t[0]))
    tree = {}
    root_idx = build(nodes, tree)
    pre, post = [], []
    preorder_traverse(root_idx, tree, pre)
    postorder_traverse(root_idx, tree, post)
    return [pre, post]
