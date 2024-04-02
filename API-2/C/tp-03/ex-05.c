#include <stdio.h>

int Ackerman_rec(int m, int n) {
  if (m > 0 && n > 0) {
    return Ackerman_rec(m - 1, Ackerman_rec(m, n - 1));
  }
  if (n > 0 && m == 0) {
    return n + 1;
  }
  return Ackerman_rec(m - 1, 1);
}

int main() {
  int m, n;
  printf("Entrez deux nombres entiers: ");
  scanf("%d %d", &m, &n);
  printf("La fonction d'Ackerman de (%d, %d) est %d.\n", m, n,
         Ackerman_rec(m, n));
  return 0;
}
