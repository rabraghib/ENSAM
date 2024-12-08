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
