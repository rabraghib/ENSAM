#include "_TD-01.h"

void splitList(Node* head, Node** positiveList, Node** negativeList) {
    *positiveList = NULL;
    *negativeList = NULL;
    Node** positiveTail = positiveList;
    Node** negativeTail = negativeList;

    while (head != NULL) {
        if (head->value >= 0) {
            *positiveTail = createNode(head->value);
            positiveTail = &((*positiveTail)->next);
        } else {
            *negativeTail = createNode(head->value);
            negativeTail = &((*negativeTail)->next);
        }
        head = head->next;
    }
}
