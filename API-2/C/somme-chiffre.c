#include <ctype.h>
#include <stdio.h>

long sommeChiffres(char *N) {
  int signe = 1;
  long somme = 0;
  while (*N != '\0') {
    if (*N == '-') {
      signe = -1;
      N++;
    }
    if (isdigit(*N)) {
      somme += (*N - '0') * signe;
      signe = 1;
    } else {
      return -1;
    }
    N++;
  }
  return somme;
}

int main() {
  char N[10000];
  scanf("%s", &N);
  printf("%ld", sommeChiffres(N));
  return 0;
}
