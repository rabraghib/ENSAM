// TP 1 Ex6
#include <stdio.h>

int factorielle(int n)
{
  int f = 1;
  for (int i = 1; i <= n; i++)
  {
    f *= i;
  }
  return f;
}

int main()
{
  int n, p, c, d;
  printf("Entrez n et p: ");
  scanf("%d %d", &n, &p);
  d = n - p;
  if (d < 0)
  {
    printf("n doit être supérieur ou égal à p.\n");
  }
  else
  {
    c = factorielle(n) / (factorielle(p) * factorielle(d));
    printf("Le nombre de combinaisons de %d parmi %d est: %d\n", p, n, c);
  }
  return 0;
}
