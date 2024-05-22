#include <stdio.h>
#include <stdlib.h>

int bintodec(int *T, int n) {
  int res = 0;

  for (int i = 0; i < n; i++) {
    if (T[i] != 0 && T[i] != 1) {
      return -1;
    }
    res = res * 2 + T[i];
  }

  return res;
}

void saisirTab(int *T, int n) {
  int i;
  for (i = 0; i < n; i++) {
    scanf("%d", T + i);
  }
}

int main() {

  int n, res;
  int *A;
  scanf("%d", &n);
  A = (int *)malloc(n * sizeof(int));
  saisirTab(A, n);

  res = bintodec(A, n);

  if (res == -1) {
    printf("INVALIDE");
  } else {
    printf("%d", res);
  }

  free(A);
  return 0;
}
