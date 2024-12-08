#include "_TD-01.h"

const int TESTING_ARRAY_LENGTH = 13;
const int TESTING_ARRAY[] = {-14,7,2,-3,7,4,0,8,7,-9,3, 5,7};

void tests_TD_01_EX_01()
{
    Node* head = arrayToLinkedList(TESTING_ARRAY,TESTING_ARRAY_LENGTH);
    printf("Linked List: ");
    printLinkedList(head);
    printf("le max est: %d\n", maxLinkedList(head));
    printf("le max rec est: %d\n", maxLinkedListRec(head));
}

void tests_TD_01_EX_02()
{
    Node* l1 = arrayToLinkedList(TESTING_ARRAY,TESTING_ARRAY_LENGTH);
    Node* l2 = arrayToLinkedList(TESTING_ARRAY,TESTING_ARRAY_LENGTH);
    printf("L1: ");
    printLinkedList(l1);
    printf("L2: ");
    printLinkedList(l1);
    concatenateLists(&l1, l2);
    printf("RESULT: ");
    printLinkedList(l1);
}

void tests_TD_01_EX_03()
{
    Node* posL, * negL;
    Node* head = arrayToLinkedList(TESTING_ARRAY,TESTING_ARRAY_LENGTH);
    printf("Linked List: ");
    printLinkedList(head);
    splitList(head,&posL,&negL);
    printf("Positive Elements: ");
    printLinkedList(posL);
    printf("Negative Elements: ");
    printLinkedList(negL);
}

void tests_TD_01_EX_04()
{
    Node* head = arrayToLinkedList(TESTING_ARRAY, TESTING_ARRAY_LENGTH);
    printf("List: ");
    printLinkedList(head);

    Node* t = getListNodeAt(head, 2);
    Node* v = getListNodeAt(head, 4);
    printf("Swapping: %d and %d\n", t->value, v->value);

    swapListNodes(&head, t, v);

    printf("Linked List after swap: ");
    printLinkedList(head);
}

void tests_TD_01_EX_05() {
    Node* head = arrayToLinkedList(TESTING_ARRAY, TESTING_ARRAY_LENGTH);
    printf("List: ");
    printLinkedList(head);

    removeOccurrences(&head, 3);
    printf("List after removing 3: ");
    printLinkedList(head);

    keepFirstKOccurrences(&head, 7, 2);
    printf("Only first 2 occurrences of 7: ");
    printLinkedList(head);

    keepFirstOccurrences(&head);
    printf("Only first occurrences of each number: ");
    printLinkedList(head);
}

void tests_TD_01_EX_06() {
    Node* head = arrayToLinkedList(TESTING_ARRAY, TESTING_ARRAY_LENGTH);
    printf("List: ");
    printLinkedList(head);

    head = reverseLinkedListRec(head);
    printf("List after reverse (rec): ");
    printLinkedList(head);

    head = reverseLinkedListIter(head);
    printf("List after reverse (iter): ");
    printLinkedList(head);
}

void tests_TD_01_EX_07() {
    Node* head = arrayToLinkedList(TESTING_ARRAY, TESTING_ARRAY_LENGTH);

    printf("List: ");
    printLinkedList(head);

    convertToCircular(head);
    printf("List after converting to circular: ");
    printLinkedList(head);
}

void tests_TD_01_EX_08() {
    int x;
    PolNode* head = constructPolynomial();
    displayPolynomial(head);
    printf("\n");
    printf("Donnez x: ");
    scanf("%d", &x);
    printf("P(%d) = %d", x, evaluatePolynomial(head, x));
}

void tests_TD_01_EX_09() {
    Node* head = createSortedLinkedList(TESTING_ARRAY, TESTING_ARRAY_LENGTH);
    printf("List: ");
    printLinkedList(head);
}

DNode* createDNode(int data)
{
    DNode* node = (DNode*) malloc(sizeof(DNode));
    node->value = data;
    node->next = NULL;
    return node;
}
DNode* arrayToDLinkedList(int* arr, int n)
{
    if (n == 0) {
        return NULL;
    }
    int i;
    DNode* head = createDNode(arr[0]);
    DNode* current = head;
    for (i = 1; i < n; i++) {
        current->next = createDNode(arr[i]);
        current = current->next;
    }
    return head;
}
void printDLinkedList(DNode* node)
{
    if(node == NULL) return;
    DNode* current = node;
    do {
        printf("%d (%d)", current->value, current->prev != NULL ? current->prev->value : -1);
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
void tests_TD_01_EX_10() {
    DNode* head = arrayToDLinkedList(TESTING_ARRAY, TESTING_ARRAY_LENGTH);
    createBackwardLinks(head);
    printf("List: ");
    printLinkedList(head);
}


void tests_TD_01_EX_11() {}

void tests_TD_01_EX_12() {}

void tests_TD_01()
{
    printf("TD_01_EX_01---------------------------------------------------\n");
    tests_TD_01_EX_01();
    printf("\n");

    printf("TD_01_EX_02---------------------------------------------------\n");
    tests_TD_01_EX_02();
    printf("\n");

    printf("TD_01_EX_03---------------------------------------------------\n");
    tests_TD_01_EX_03();
    printf("\n");

    printf("TD_01_EX_04---------------------------------------------------\n");
    tests_TD_01_EX_04();
    printf("\n");

    printf("TD_01_EX_05---------------------------------------------------\n");
    tests_TD_01_EX_05();
    printf("\n");

    printf("TD_01_EX_06---------------------------------------------------\n");
    tests_TD_01_EX_06();
    printf("\n");

    printf("TD_01_EX_07---------------------------------------------------\n");
    tests_TD_01_EX_07();
    printf("\n");

    printf("TD_01_EX_08---------------------------------------------------\n");
    tests_TD_01_EX_08();
    printf("\n");

    printf("TD_01_EX_09---------------------------------------------------\n");
    tests_TD_01_EX_09();
    printf("\n");

    printf("TD_01_EX_10---------------------------------------------------\n");
    tests_TD_01_EX_10();
    printf("\n");

    printf("TD_01_EX_11---------------------------------------------------\n");
    tests_TD_01_EX_11();
    printf("\n");

    printf("TD_01_EX_12---------------------------------------------------\n");
    tests_TD_01_EX_12();
    printf("\n");
}

