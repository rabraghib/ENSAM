#include <stdio.h>

int main()
{
  int n, u, i;
  printf("Entrez n: ");
  scanf("%d", &n);
  u = 1;
  for (i = 1; i <= n; i++)
  {
    u = 6 * u + 4;
  }
  printf("La valeur de la suite pour n = %d est: %d\n", n, u);
  return 0;
}
