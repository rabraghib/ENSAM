#include "linkedList.h"

Node* createNode(int data)
{
    Node* node = (Node*) malloc(sizeof(Node));
    node->value = data;
    node->next = NULL;
    return node;
}

Node* arrayToLinkedList(int* arr, int n)
{
    if (n == 0) {
        return NULL;
    }
    int i;
    Node* head = createNode(arr[0]);
    Node* current = head;
    for (i = 1; i < n; i++) {
        current->next = createNode(arr[i]);
        current = current->next;
    }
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

Node* reverseLinkedList(Node* node)
{
    if(node == NULL) return NULL;
    Node* current = node;
    Node* prev = NULL;
    while(current != NULL) {
        Node* temp = current->next;
        current->next = prev;
        prev = current;
        current = temp;
    }
    return prev;
}

int hasCycle(Node* head)
{
    Node* fast = head;
    Node* slow = head;
    while(fast != NULL && fast->next != NULL) {
        slow = slow->next;
        fast = fast->next->next;
        if (slow == fast) {
            return 1;
        }
    }
    return 0;
}

void convertToCycle(Node* head)
{
    int cycleExists = hasCycle(head);
    if (cycleExists) return;
    Node* last = head;
    while (last->next != NULL) {
        last = last->next;
    }
    last->next = head;
}