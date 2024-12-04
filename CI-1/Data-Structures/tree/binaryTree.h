#ifndef BINARYTREE_H
#define BINARYTREE_H

#include <math.h>
#include <stdio.h>
#include <stdlib.h>


typedef struct ARBNode {
    int value;
    struct ARBNode *left;
    struct ARBNode *right;
} ARBNode;

ARBNode* createARBNode(int);
ARBNode* insertARB(ARBNode*, int);
void printARB(ARBNode*, int);
int tailleARB(ARBNode*);
int hauteurARB(ARBNode*);

#endif //BINARYTREE_H
