#include <stdio.h>

int NombreChiffre(long N) {
  int count = 0;
  if (N < 0) {
    N = -N;
  }
  do {
    N /= 10;
    count++;
  } while (N > 0);
  return count;
}

int main() {
  long N;
  scanf("%ld", &N);
  printf("%d", NombreChiffre(N));
  return 0;
}
