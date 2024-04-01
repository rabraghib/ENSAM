// TP 01 Ex2
#include <stdio.h>

int main() {
  float a, b, c, delta, x1, x2;
  printf("Entrez les coefficients de l'équation (a, b, c): ");
  scanf("%f %f %f", &a, &b, &c);
  delta = b * b - 4 * a * c;
  if (delta < 0) {
    printf("L'équation n'a pas de solution réelle.\n");
    printf(
        "Les solutions complexes de l'équation sont : %f + i*%f et %f - i*%f\n",
        -b / (2 * a), sqrt(-delta) / (2 * a), -b / (2 * a),
        sqrt(-delta) / (2 * a));
  } else if (delta == 0) {
    x1 = -b / (2 * a);
    printf("La solution réelle double de l'équation est : %f\n", x1);
  } else {
    x1 = (-b + sqrt(delta)) / (2 * a);
    x2 = (-b - sqrt(delta)) / (2 * a);
    printf("Les solutions réelles de l'équation sont : %f et %f\n", x1, x2);
  }
  return 0;
}
