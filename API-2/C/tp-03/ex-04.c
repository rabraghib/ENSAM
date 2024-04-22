#include <stdio.h>

// O(infinity)
int syracuse_rec(int U, int n) {
  if (U == 1) {
    return n + 1;
  }
  if (U % 2 == 0) {
    return syracuse_rec(U / 2, n + 1);
  }
  return syracuse_rec(3 * U + 1, n + 1);
}

int syracuse_it(int U, int n) {
  while (U != 1) {
    if (U % 2 == 0) {
      U /= 2;
    } else {
      U = 3 * U + 1;
    }
    n++;
  }
  return n + 1;
}

int main() {
  int U;
  printf("La conjecture de Syracuse est un problème mathématique non résolu "
         "qui consiste à déterminer si la suite de Syracuse atteint toujours 1 "
         "(cycle 1-4-2-1-4-...) pour tout entier positif U0.\n\n");
  printf("Entrez un nombre entier pour debut la suite: ");
  scanf("%d", &U);
  printf("La suite de Syracuse devient cyclique après %d termes (récursif).\n",
         syracuse_rec(U, 0));
  printf("La suite de Syracuse devient cyclique après %d termes (itératif).\n",
         syracuse_it(U, 0));
  return 0;
}
