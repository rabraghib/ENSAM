#include "functions.h"

int JosephAlivePos(Node* head, int k)
{
    if (head == head->next)
        return head->value;
    Node* curr = getListNodeAt(head, k-1);
    Node* next = curr->next;
    printf("[SOS] %02d killed %02d\n", head->value, curr->value);
    int newK = curr->value;
    removeListNode(curr);
    return JosephAlivePos(next, newK);
}

int main()
{
    int n = 60;
    int initialK = 42, alivePos;
    Node* head = createCircularList(n);
    printLinkedList(head);
    alivePos = JosephAlivePos(head, initialK);
    printf("The number who will live at the end is %d\n", alivePos);
    return 0;
}
