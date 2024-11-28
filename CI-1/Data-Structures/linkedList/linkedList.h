#ifndef LINKED_LIST_H
#define LINKED_LIST_H

#include <stdio.h>
#include <stdlib.h>

typedef struct node {
    int value;
    struct node *next;
} Node;

Node* createNode(int);
void printLinkedList(Node*);
Node* arrayToLinkedList(int*, int);
Node* reverseLinkedList(Node*);
Node* getListNodeAt(Node*, int);
int hasCycle(Node*);
void removeListNode(Node*);
void convertToCycle(Node*);

#endif //LINKED_LIST_H
