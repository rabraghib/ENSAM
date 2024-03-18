#include <stdio.h>

int main()
{
  Serie1();
  // Serie2();
  // Serie3();
  return 0;
}

void Serie1()
{
  int n, s = 0;
  printf("Entrez n: ");
  scanf("%d", &n);
  for (int i = 1; i <= n; i++)
  {
    s += i * i;
  }
  printf("La valeur de la série pour n = %d est: %d\n", n, s);
}

void Serie2()
{
  int n, m, s = 0;
  printf("Entrez n et m: ");
  scanf("%d %d", &n, &m);
  for (int i = 1; i <= n; i++)
  {
    for (int j = 0; j <= m; j++)
    {
      s += 1 / (i + j);
    }
  }
  printf("La valeur de la série pour n = %d et m = %d est: %d\n", n, m, s);
}

void Serie3()
{
  int n, m, s = 0, p = 1;
  printf("Entrez n et m: ");
  scanf("%d %d", &n, &m);
  for (int i = 1; i <= n; i++)
  {
    s = 0;
    for (int j = 1; j <= m; j++)
    {
      s += (i + j) / (i * j);
    }
    p *= s;
  }
  printf("La valeur de la série pour n = %d et m = %d est: %d\n", n, m, s);
}
