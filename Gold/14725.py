import sys
input=sys.stdin.readline
n=int(input().strip())

class Node(object):
    def __init__(self):
        self.children={}

class Trie(object):
    def __init__(self):
        self.root=Node()
    def insert(self,tokens):
        node=self.root
        for tk in tokens:
            if tk not in node.children:
                node.children[tk]=Node()
            node=node.children[tk]

def dfs(node,depth):
    for key in sorted(node.children.keys()):
        print("--"*depth+key)
        dfs(node.children[key],depth+1)
trie=Trie()
for _ in range(n):
    parts=input().split()
    k=int(parts[0])
    tokens=parts[1:]
    trie.insert(tokens)
dfs(trie.root,0)
