#include <stdio.h>

int main()
{
  int n, u, u1, u2, i;
  printf("Entrez n: ");
  scanf("%d", &n);
  u1 = 0;
  u2 = 1;
  for (i = 2; i <= n; i++)
  {
    u = 6 * u2 - 9 * u1;
    u1 = u2;
    u2 = u;
  }
  printf("La valeur de la suite pour n = %d est: %d\n", n, u);
  return 0;
}
