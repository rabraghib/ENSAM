#include <stdio.h>

int main()
{
  Diviseurs();
  // CarreParfait();
  // Premier();
  return 0;
}

void Diviseurs()
{
  int n, i;
  printf("Entrez n: ");
  scanf("%d", &n);
  printf("Les diviseurs de %d sont: ", n);
  for (i = 1; i <= n; i++)
  {
    if (n % i == 0)
    {
      printf("%d ", i);
    }
  }
  printf("\n");
}

void CarreParfait()
{
  int n, i;
  printf("Entrez n: ");
  scanf("%d", &n);
  i = 0;
  while (i * i < n)
  {
    i++;
  }
  if (i * i == n)
  {
    printf("%d est un carré parfait.\n", n);
  }
  else
  {
    printf("%d n'est pas un carré parfait.\n", n);
  }
}

void Premier()
{
  int n, i;
  printf("Entrez n: ");
  scanf("%d", &n);
  int i = 2;
  while (i < n && n % i != 0)
  {
    i++;
  }
  if (i == n)
  {
    printf("%d est un nombre premier.\n", n);
  }
  else
  {
    printf("%d n'est pas un nombre premier.\n", n);
  }
}
