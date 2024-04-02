#include <stdio.h>

int main() {
  void saisir(int *T, int n);
  void afficher(int *T, int n);
  int X, A[100], n;
  int *P1 = A, *P2;
  do {
    printf("Entrez la taille de A: ");
    scanf("%d", &n);
  } while (n < 0 || n > 100);
  printf("Entrez les éléments de A: ");
  saisir(A, n);
  printf("Entrez X: ");
  scanf("%d", &X);
  while (P1 < A + n) {
    if (*P1 == X) {
      P2 = P1;
      n--;
      while (P2 < A + n) {
        *P2 = *(P2 + 1);
        P2++;
      }
    } else {
      P1++;
    }
  }
  printf("Le tableau A après la suppression de %d: ", X);
  afficher(A, n);
}

void saisir(int *T, int n) {
  for (int i = 0; i < n; i++) {
    scanf("%d", T + i);
  }
}

void afficher(int *T, int n) {
  for (int i = 0; i < n; i++) {
    printf("%d ", *(T + i));
  }
  printf("\n");
}
