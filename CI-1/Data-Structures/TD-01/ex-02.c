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
