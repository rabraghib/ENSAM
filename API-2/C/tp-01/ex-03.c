// TP 1 Ex3
#include <stdio.h>

int main() {
  int a, b, c, somme, i;           // 1
  printf("Entrez deux entiers: "); // 1
  scanf("%d %d", &a, &b);          // 1
  if (a > b) {                     // 1
    c = a;                         // 1
    a = b;                         // 1
    b = c;                         // 1
  }
  somme = 0;                 // 1
  for (i = a; i <= b; i++) { // 1 + (1 + 1 + 1) (b-a+1)
    somme += i;
  }
  printf("La somme des entiers entre %d et %d est : %d\n", a, b, somme); // 1
  return 0;
}

/*

Complexity:

Memory: o(1)

Temps: o(b-a)




*/
