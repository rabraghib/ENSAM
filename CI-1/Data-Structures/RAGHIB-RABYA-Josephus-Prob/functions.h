#ifndef FUNCTIONS_H
#define FUNCTIONS_H

#include <stdio.h>
#include <stdlib.h>

typedef struct node {
    int value;
    struct node *next;
} Node;

Node* createNode(int value);
Node* createCircularList(int n);
void printLinkedList(Node* head);
Node* getListNodeAt(Node* head, int index);
void removeListNode(Node* node);

#endif //FUNCTIONS_H
