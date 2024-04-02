#include <stdio.h>

int som_car(int n) {
  if (n == 1) {
    return 1;
  }
  return n * n + som_car(n - 1);
}

int main() {
  int n;
  printf("Entrez un nombre entier: ");
  scanf("%d", &n);
  printf("La somme des carrés des %d premiers entiers est %d.\n", n,
         som_car(n));
  return 0;
}
