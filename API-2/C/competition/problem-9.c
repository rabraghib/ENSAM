#include <stdio.h>
#include <stdlib.h>

typedef struct _n {
  int value;
  struct _n *next;
} Node;

Node *create() {
  Node *temp;
  temp = (Node *)malloc(sizeof(Node));
  temp->next = NULL;
  scanf("%d", &temp->value);
  return temp;
}

int main() {
  int n, x;
  Node *root;
  Node *curr;
  scanf("%d", &n);
  if (n < 1) {
    return 0;
  }
  root = create();
  curr = root;
  for (int i = 1; i < n; i++) {
    curr->next = create();
    curr = curr->next;
  }

  scanf("%d", &x);

  while (root != NULL && root->value == x) {
    root = root->next;
  }
  curr = root;
  while (curr != NULL && curr->next != NULL) {
    if (curr->next->value == x) {
      curr->next = curr->next->next;
    }
    curr = curr->next;
  }

  curr = root;
  while (curr != NULL) {
    printf("%d", curr->value);
    if (curr->next != NULL) {
      printf("->");
    }
    curr = curr->next;
  }

  return 0;
}
