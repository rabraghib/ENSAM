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

int somme(int *T, int n) {
  int s = 0;
  for (int i = 0; i < n; i++) {
    s += *(T + i);
  }
  return s;
}

int main() {
  int T[100], N;
  do {
    printf("Entrez la taille de T: ");
    scanf("%d", &N);
  } while (N < 0 || N > 100);
  printf("Entrez les éléments de T: ");
  saisir(T, N);
  printf("Les éléments de T: ");
  afficher(T, N);
  printf("La somme des éléments de T: %d\n", somme(T, N));
  return 0;
}
