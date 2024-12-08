## Josephus Problem

The **Josephus Problem** is a theoretical problem related to a certain elimination game. In this problem, `n` people are arranged in a circle and numbered from `1` to `n`. Starting with a given position `k`, a person is eliminated, and the process continues with the next person in the circle. The elimination progresses until only one person remains. The challenge is to determine the position of the last survivor.

In this variation:

- The first elimination begins with the number `k`. For example, if `k = 42`, the person at position `42` is the first to die.
- After each elimination, the next elimination occurs at the position of the eliminated number. Specifically, the `k`th element, counting from the first alive member after the eliminated person, is the next to die.
- This process continues until only one person remains.

The goal is to determine which position will survive this sequence of eliminations.

## Implementation

**File: main.c**

```c
#include "functions.h"

int JosephAlivePos(Node* head, int k)
{
    if (head == head->next)
        return head->value;
    Node* curr = getListNodeAt(head, k-1);
    Node* next = curr->next;
    printf("[SOS] %02d killed %02d\n", head->value, curr->value);
    int newK = curr->value;
    removeListNode(curr);
    return JosephAlivePos(next, newK);
}

int main()
{
    int n = 60;
    int initialK = 42, alivePos;
    Node* head = createCircularList(n);
    printLinkedList(head);
    alivePos = JosephAlivePos(head, initialK);
    printf("The number who will live at the end is %d\n", alivePos);
    return 0;
}
```

**File: functions.h**

```c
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
```

**File: functions.c**

```c
#include "functions.h"

Node* getListNodeAt(Node* head, int index)
{
    int i = 0;
    while (head != NULL && i < index) {
        head = head->next;
        i++;
    }
    return head;
}

void removeListNode(Node* node)
{
    Node* parent = node->next;
    while (parent->next != node) {
        parent = parent->next;
    }

    parent->next = node->next;
    free(node);
}


Node* createNode(int data)
{
    Node* node = (Node*) malloc(sizeof(Node));
    node->value = data;
    node->next = NULL;
    return node;
}

Node* createCircularList(int n)
{
    int i;
    Node* head = createNode(1);
    Node* current = head;
    for (i = 2; i <= n; i++) {
        current->next = createNode(i);
        current = current->next;
    }
    current->next = head;
    return head;
}


void printLinkedList(Node* node)
{
    if(node == NULL) return;
    Node* current = node;
    do {
        printf("%d", current->value);
        if (current->next != NULL) {
            printf("->");
        }
        current = current->next;
    } while(current != NULL && current != node);
    if (current == node) {
        printf("...REPEAT");
    }
    printf("\n");
}
```
