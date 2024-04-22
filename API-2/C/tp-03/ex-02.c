#include <stdio.h>

// o(n)
int somme_div(int n) {
  int somme = 0;
  for (int i = 1; i < n; i++) {
    if (n % i == 0) { // 1
      somme += i;     // 1
    }
  }
  return somme;
}

int parfait(int n) { return somme_div(n) == n; }

int main() {
  int n;
  printf("Entrez un nombre entier: ");
  scanf("%d", &n);
  if (parfait(n)) {
    printf("Le nombre %d est parfait.\n", n);
  } else {
    printf("Le nombre %d n'est pas parfait.\n", n);
  }
  return 0;
}
