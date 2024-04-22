#include <stdio.h>

// O(n)
void rechercher(int *T, int n, int val) {
  int pos = -1;
  for (int i = 0; i < n; i++) {
    if (*(T + i) == val) {
      pos = i;
      break;
    }
  }
  if (pos == -1) {
    printf("La valeur %d n'existe pas dans le tableau.\n", val);
  } else {
    printf("La valeur %d existe dans le tableau à la position %d.\n", val, pos);
  }
}

int main() {
  void saisir(int *T, int n);
  void afficher(int *T, int n);
  int T[100], N, val;
  do {
    printf("Entrez la taille de T: ");
    scanf("%d", &N);
  } while (N < 0 || N > 100);
  printf("Entrez les éléments de T: ");
  saisir(T, N);
  printf("Les éléments de T: ");
  afficher(T, N);
  printf("Entrez une valeur à rechercher: ");
  scanf("%d", &val);
  rechercher(T, N, val);
  return 0;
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
