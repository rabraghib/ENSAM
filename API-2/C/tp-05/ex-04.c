#include <stdio.h>

struct Enregistrement {
  int matricule;
  char nom[100];
  char prenom[100];
};

int main(void) {
  int n;
  struct Enregistrement e;
  struct Enregistrement T[100];
  FILE *file = fopen("EnsamApi2.txt", "w");
  if (file == NULL) {
    printf("Error: Unable to open the file.\n");
    return 1;
  }
  do {
    printf("Enter le nombre d'enregistrements: ");
    scanf("%d", &n);
  } while (n < 1 || n > 100);
  for (int i = 0; i < n; i++) {
    printf("Enregistrement %d:\n", i + 1);
    printf("-Enter le matricule: ");
    scanf("%d", &T[i].matricule);
    printf("-Enter le nom: ");
    scanf("%s", T[i].nom);
    printf("-Enter le prenom: ");
    scanf("%s", T[i].prenom);
  }
  for (int i = 0; i < n; i++) {
    fprintf(file, "%d %s %s\n", T[i].matricule, T[i].nom, T[i].prenom);
  }
  fclose(file);
  // Lecture
  file = fopen("EnsamApi2.txt", "r");
  if (file == NULL) {
    printf("Error: Unable to open the file.\n");
    return 1;
  }
  while (fscanf(file, "%d %s %s", &e.matricule, e.nom, e.prenom) != EOF) {
    printf("%d\t%s\t%s\n", e.matricule, e.nom, e.prenom);
  }
  return 0;
}
