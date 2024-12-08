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
