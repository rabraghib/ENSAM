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