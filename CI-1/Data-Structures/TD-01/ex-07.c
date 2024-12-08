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
