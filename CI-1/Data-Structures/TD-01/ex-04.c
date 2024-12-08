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
