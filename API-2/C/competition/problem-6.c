#include <stdio.h>
#include <stdlib.h>

void saisirTab(int *T, int n) {
  int i;
  for (i = 0; i < n; i++) {
    scanf("%d", T + i);
  }
}

int main() {

  int n, m;
  int *A, *B, *C;
  scanf("%d", &n);
  A = (int *)malloc(n * sizeof(int));
  saisirTab(A, n);
  scanf("%d", &m);
  B = (int *)malloc(m * sizeof(int));
  saisirTab(B, m);

  C = (int *)malloc((n + m) * sizeof(int));

  for (int i = 0; i < n + m; i++) {
    if (i < n) {
      C[i] = A[i];
    } else {
      C[i] = B[i - n];
    }
  }

  for (int i = 0; i < n + m; i++) {
    printf("%d ", C[i]);
  }

  free(A);
  free(B);
  free(C);

  return 0;
}
