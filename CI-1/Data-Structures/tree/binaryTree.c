#include "binaryTree.h"

ARBNode* createARBNode(int value)
{
    ARBNode* node = (ARBNode*)malloc(sizeof(ARBNode));
    node->left = NULL;
    node->right = NULL;
    node->value = value;
    return node;
}

ARBNode* insertARB(ARBNode* root, int value)
{
    if (root == NULL) {
        root = createARBNode(value);
    } else {
        if (value > root->value) {
            root->right = insertARB(root->right, value);
        } else {
            root->left = insertARB(root->left, value);
        }
    }
    return root;
}

void printARB(ARBNode* root, int m)
{
    if (root == NULL) return;
    switch (m) {
        case 1:
            printf("%d ", root->value);
            printARB(root->left, m);
            printARB(root->right, m);
            break;
        case 2:
            printARB(root->left, m);
            printf("%d ", root->value);
            printARB(root->right, m);
            break;
        case 3:
            printARB(root->left, m);
            printARB(root->right, m);
            printf("%d ", root->value);
            break;
        default:
            printf("Invalid mode");
    }
}

int tailleARB(ARBNode* root)
{
    if (root == NULL) return 0;
    return tailleARB(root->left) + tailleARB(root->right) + 1;
}

int hauteurARB(ARBNode* root)
{
    if (root == NULL) return 0;
    return fmax(hauteurARB(root->left),hauteurARB(root->right)) + 1;

}