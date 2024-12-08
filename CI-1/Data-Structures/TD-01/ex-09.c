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