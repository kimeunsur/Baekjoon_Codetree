#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int key;
    struct Node *left, *right;
} Node;

Node* new(int k){ Node* n=(Node*)malloc(sizeof(Node)); n->key=k; n->left=n->right=NULL; return n; }

Node* insert(Node* r, int k){
    if(!r) return new(k);
    if(k < r->key) r->left  = insert(r->left,  k);
    else            r->right = insert(r->right, k); // <= 포함 → 중복은 오른쪽
    return r;
}

void preorder(Node* r){
    if(!r) return;
    printf("%d ", r->key);
    preorder(r->left);
    preorder(r->right);
}
