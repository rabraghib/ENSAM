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
