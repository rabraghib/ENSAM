#include <stdio.h>

int main(void) {
  int day;
  char days[][20] = {"Jour invalide", "Lundi",    "Mardi",  "Mercredi",
                     "Jeudi",         "Vendredi", "Samedi", "Dimanche"};
  printf("Enter un nomber entre 1 et 7: ");
  scanf("%d", &day);
  if (day < 1 || day > 7) {
    day = 0;
  }
  printf("Le jour de la semaine correspondant est: %s\n", days[day]);
  return 0;
}
