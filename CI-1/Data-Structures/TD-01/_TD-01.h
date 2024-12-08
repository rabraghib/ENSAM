#ifndef TD_01_H
#define TD_01_H

#include "../myLibrary.h"

void tests_TD_01();

// EX 01
int maxLinkedList(Node*) ;
int maxLinkedListRec(Node*);

// EX 02
void concatenateLists(Node**, Node*);

// EX 03
void splitList(Node*, Node**, Node**);

// EX 04
void swapListNodes(Node**, Node*, Node*);

// EX 05
void removeOccurrences(Node**, int);
void keepFirstKOccurrences(Node**, int, int);
void keepFirstOccurrences(Node**);

// EX 06
Node* reverseLinkedListRec(Node*);
Node* reverseLinkedListIter(Node*);

// EX 07
void convertToCircular(Node*);

// EX 08
typedef struct PolNode {
    int cof;
    int exp;
    struct PolNode *next;
} PolNode;

PolNode* createPolyNode(int, int);
PolNode* constructPolynomial();
int evaluatePolynomial(PolNode*, int);
void displayPolynomial(PolNode*);

// EX 09
Node* createSortedLinkedList(int*, int);

// EX 10
typedef struct DNode {
    int value;
    struct DNode *next;
    struct DNode *prev;
} DNode;
void createBackwardLinks(DNode *);

// EX 11

// EX 12


#endif //TD_01_H
