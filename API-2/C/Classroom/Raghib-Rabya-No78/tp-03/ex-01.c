#include <stdio.h>

int NombreDeChiffres(int N) {
  if (N < 0) {
    N = -N;
  }
  int count = 0;
  do {
    N /= 10;
    count++;
  } while (N > 0);
  return count;
}

int main() {
  int N;
  printf("Entrez un nombre entier: ");
  scanf("%d", &N);
  printf("Le nombre %d a %d chiffres.\n", N, NombreDeChiffres(N));
  return 0;
}
