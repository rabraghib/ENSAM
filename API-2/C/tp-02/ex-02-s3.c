#include <stdio.h>

int main()
{
  int n, u, i;
  printf("Entrez n: ");
  scanf("%d", &n);
  u = 4;
  for (i = 1; i <= n; i++)
  {
    if (i % 2 == 0)
    {
      u /= 2;
    }
    else
    {
      u = (u + 1) / 2;
    }
  }
  printf("La valeur de la suite pour n = %d est: %d\n", n, u);
  return 0;
}
