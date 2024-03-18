// TP 1 Ex5
#include <stdio.h>

int main()
{
  int nombre, nombreEnvers = 0;
  printf("Entrez un nombre: ");
  scanf("%d", &nombre);
  while (nombre > 0)
  {
    nombreEnvers = nombreEnvers * 10 + (nombre % 10);
    nombre /= 10;
  }
  printf("Le nombre à l'envers est: %d\n", nombreEnvers);
  return 0;
}
