#include "_TD-01.h"
#include <math.h>

PolNode* createPolyNode(int cof, int exp)
{
    PolNode* node = (PolNode*)malloc(sizeof(PolNode));
    node->cof = cof;
    node->exp = exp;
    node->next = NULL;
    return node;
}   

PolNode* constructPolynomial()
{
    int n, i;
    do {
        printf("Enter nombre des terms: ");
        scanf("%d", &n);
    } while (n <= 0);
    PolNode* head = NULL;
    PolNode* tail = NULL;
    for (i = 0; i < n; i++)
    {
        int cof, exp;
        printf("Enter the coefficient of term %d: ", i + 1);
        scanf("%d", &cof);
        printf("Enter the exponent of term %d: ", i + 1);
        scanf("%d", &exp);
        PolNode* node = createPolyNode(cof, exp);
        if (head == NULL)
        {
            head = tail = node;
        }
        else
        {
            tail->next = node;
            tail = node;
        }
        printf("\n");
    }
    return head;
}


int evaluatePolynomial(PolNode* head, int x)
{
    int result = 0;
    PolNode* node = head;
    while (node != NULL) {
        result += node->cof *pow(x, node->exp);
        node = node->next;
    }
    return result;
}

void displayPolynomial(PolNode* head)
{
    PolNode* current = head;
    printf("P(x) = ");
    while (current != NULL)
    {
        if (current->exp == 0)
            printf("%d", current->cof);
        else if (current->exp == 1)
            printf("%dx", current->cof);
        else
            printf("%dx^%d", current->cof, current->exp);
        current = current->next;
        if (current != NULL)
        {
            printf(" + ");
        }
    }
    printf("\n");
}
