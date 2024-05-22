#include <stdio.h>
#include <stdlib.h>

void insertStart(int *T, int x, int n) {
  for (int i = n; i > 0; i--) {
    T[i] = T[i - 1];
  }
  T[0] = x;
}

int main() {

  int n, x;
  int *A;
  scanf("%d", &n);
  A = (int *)malloc(n * sizeof(int));

  for (int i = 0; i < n; i++) {
    scanf("%d", &x);
    insertStart(A, x, i);
  }

  for (int i = 0; i < n; i++) {
    printf("%d", A[i]);
    if (i != n - 1) {
      printf("->");
    }
  }

  free(A);
  return 0;
}