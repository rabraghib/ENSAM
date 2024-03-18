// TP 2 Exo 1
#include <stdio.h>

int main()
{
  int n, n0, c;
  printf("Entrez n: ");
  scanf("%d", &n);
  n0 = n;
  c = 0;
  do
  {
    n /= 10;
    c++;
  } while (n != 0);
  printf("Le nombre %d a %d chiffres.\n", n0, c);
  return 0;
}
