#include <stdio.h>
#include <stdlib.h>

int main(int argc, char *argv[]) {
  int **T;
  int n, m, i, j;
  void trouverMinMax(int **T, int n, int m);
  do {
    printf("Donner n et m: ");
    scanf("%d %d", &n, &m);
  } while (n <= 0 || m <= 0);
  T = (int **)malloc(n * sizeof(int *));
  for (i = 0; i < n; i++) {
    T[i] = (int *)malloc(m * sizeof(int));
    for (j = 0; j < m; j++) {
      printf("Donner T[%d][%d]: ", i, j);
      scanf("%d", T[i] + j);
    }
  }
  trouverMinMax(T, n, m);
  for (i = 0; i < n; i++)
    free(T[i]);
  free(T);
  return 0;
}

void trouverMinMax(int **T, int n, int m) {
  int i, j, jmin, imax;
  for (i = 0; i < n; i++) {
    jmin = 0;
    imax = 0;
    for (j = 0; j < m; j++)
      if (T[i][j] > T[i][jmin])
        jmin = j;
    for (i = 0; i < n; i++) {
      if (T[i][jmin] < T[imax][jmin])
        imax = i;
    }
    if (imax == i) {
      printf("MinMax est T[%d][%d] = %d\n", imax, jmin, T[imax][jmin]);
      return;
    }
  }
  printf("MinMax n'existe pas\n");
}
