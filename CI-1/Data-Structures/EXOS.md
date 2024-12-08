
## Exercice 1

```c
#include "./_TD-01.h"

int maxLinkedList(Node* head) {
    int max = head->value;
    Node* current = head->next;
    while (current != NULL) {
        if (current->value > max) max = current->value;
        current = current->next;
    }
    return max;
}

int maxLinkedListRec(Node* head) {
    if (head->next == NULL) return head->value;
    int max = maxLinkedListRec(head->next);
    return (head->value > max) ? head->value : max;
}

```


## Exercice 2

```c
#include "./_TD-01.h"

void concatenateLists(Node** l1, Node* l2) {
    if (*l1 == NULL) {
        (*l1) = l2;
        return;
    }
    Node* current = *l1;
    while (current->next != NULL) {
        current = current->next;
    }
    current->next = l2;
}

```


## Exercice 3

```c
#include "_TD-01.h"

void splitList(Node* head, Node** positiveList, Node** negativeList) {
    *positiveList = NULL;
    *negativeList = NULL;
    Node** positiveTail = positiveList;
    Node** negativeTail = negativeList;

    while (head != NULL) {
        if (head->value >= 0) {
            *positiveTail = createNode(head->value);
            positiveTail = &((*positiveTail)->next);
        } else {
            *negativeTail = createNode(head->value);
            negativeTail = &((*negativeTail)->next);
        }
        head = head->next;
    }
}

```


## Exercice 4

```c
#include "_TD-01.h"

void swapListNodes(Node** head, Node* t, Node* v) {
    if (t == v) return;
    Node* prevT = NULL, *prevV = NULL, *current = *head;

    while (current != NULL && (prevT == NULL || prevV == NULL)) {
        if (current->next == t) prevT = current;
        if (current->next == v) prevV = current;
        current = current->next;
    }

    if (prevT != NULL) prevT->next = v;
    if (prevV != NULL) prevV->next = t;

    Node* temp = t->next;
    t->next = v->next;
    v->next = temp;

    if (*head == t) *head = v;
    else if (*head == v) *head = t;
}

```


## Exercice 5

```c
#include "_TD-01.h"

void removeOccurrences(Node** head, int x)
{
    Node* curr = *head;
    Node* prev = NULL;
    while (curr != NULL) {
        if (curr->value == x) {
            if (prev == NULL) {
                *head = curr->next;
            } else {
                prev->next = curr->next;
            }
            free(curr);
            curr = prev;
        }
        prev = curr;
        curr = curr->next;
    }
}

void keepFirstKOccurrences(Node** head, int x, int k)
{
    int count = 0;
    Node* kThOcc = NULL;
    Node* curr = *head;
    while (curr != NULL) {
        if (curr->value == x) {
            count++;
            if (count == k) {
                kThOcc = curr;
                break;
            }
        }
        curr = curr->next;
    }
    if (kThOcc != NULL) {
        removeOccurrences(&(kThOcc->next), x);
    }
}

void keepFirstOccurrences(Node** head)
{
    Node* curr = *head;
    while (curr != NULL) {
        keepFirstKOccurrences(head, curr->value, 1);
        curr = curr->next;
    }
}

```


## Exercice 6

```c
#include "_TD-01.h"

Node* reverseLinkedListRec(Node* head) {
    if (head == NULL || head->next == NULL) {
        return head;
    }
    Node* newHead = reverseLinkedListRec(head->next);
    head->next->next = head;
    head->next = NULL;
    return newHead;
}

Node* reverseLinkedListIter(Node* head) {
    Node* prev = NULL;
    Node* curr = head;
    Node* next = NULL;
    while (curr != NULL) {
        next = curr->next;
        curr->next = prev;
        prev = curr;
        curr = next;
    }
    return prev;
}

```


## Exercice 7

```c
#include "_TD-01.h"

void convertToCircular(Node* head)
{
    int cycleExists = hasCycle(head);
    if (cycleExists) return;
    Node* last = head;
    while (last->next != NULL) {
        last = last->next;
    }
    last->next = head;
}

```


## Exercice 8

```c
#include "_TD-01.h"
#include <math.h>

PolNode* createPolyNode(int cof, int exp)
{
    PolNode* node = (PolNode*)malloc(sizeof(PolNode));
    node->cof = cof;
    node->exp = exp;
    node->next = NULL;
    return node;
}   

PolNode* constructPolynomial()
{
    int n, i;
    do {
        printf("Enter nombre des terms: ");
        scanf("%d", &n);
    } while (n <= 0);
    PolNode* head = NULL;
    PolNode* tail = NULL;
    for (i = 0; i < n; i++)
    {
        int cof, exp;
        printf("Enter the coefficient of term %d: ", i + 1);
        scanf("%d", &cof);
        printf("Enter the exponent of term %d: ", i + 1);
        scanf("%d", &exp);
        PolNode* node = createPolyNode(cof, exp);
        if (head == NULL)
        {
            head = tail = node;
        }
        else
        {
            tail->next = node;
            tail = node;
        }
        printf("\n");
    }
    return head;
}


int evaluatePolynomial(PolNode* head, int x)
{
    int result = 0;
    PolNode* node = head;
    while (node != NULL) {
        result += node->cof *pow(x, node->exp);
        node = node->next;
    }
    return result;
}

void displayPolynomial(PolNode* head)
{
    PolNode* current = head;
    printf("P(x) = ");
    while (current != NULL)
    {
        if (current->exp == 0)
            printf("%d", current->cof);
        else if (current->exp == 1)
            printf("%dx", current->cof);
        else
            printf("%dx^%d", current->cof, current->exp);
        current = current->next;
        if (current != NULL)
        {
            printf(" + ");
        }
    }
    printf("\n");
}

```


## Exercice 9

```c
#include "_TD-01.h"

Node* createSortedLinkedList(int* arr, int n) {
    if (n == 0) return NULL;
    int i;
    Node* head = createNode(arr[0]);
    head->next = head;
    for (i = 1; i < n; i++) {
        Node* newNode = createNode(arr[i]);
        
        Node* current = head;
        if (newNode->value < head->value) {
            while (current->next != head) {
                current = current->next;
            }
        } else {
            while (current->next != head && current->next->value < newNode->value) {
                current = current->next;
            }
        }

        newNode->next = current->next;
        current->next = newNode;
        if (newNode->value < head->value) {
            head = newNode;
        }
    }
    return head;
}
```


## Exercice 10

```c
#include "_TD-01.h"

void createBackwardLinks(DNode *head) {
    DNode *prev = NULL;
    DNode *current = head;

    while (current != NULL) {
        current->prev = prev;
        prev = current;
        current = current->next;
    }
}

```
