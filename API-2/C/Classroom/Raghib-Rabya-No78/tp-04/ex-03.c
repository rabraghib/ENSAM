#include <stdio.h>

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

int main() {
  int A[100], B[100], n, m;
  do {
    printf("Entrez la taille de A et de B: ");
    scanf("%d %d", &n, &m);
  } while (n < 0 || m < 0 || n + m > 100);
  printf("Entrez les éléments de A: ");
  saisir(A, n);
  printf("Entrez les éléments de B: ");
  saisir(B, n);
  // Append B to A
  for (int i = 0; i < m; i++) {
    A[n + i] = B[i];
  }
  // Affichage
  printf("Le tableau A après l'ajout de B: ");
  afficher(A, n + m);
  return 0;
}
