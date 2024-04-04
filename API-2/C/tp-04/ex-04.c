#include <stdio.h>

int main() {
  int A[] = {12, 23, 34, 45, 56, 67, 78, 89, 90};
  int *P = A;

  printf("%d\n", *P + 2);
  // Output: 14 (A[0] + 2)

  printf("%d\n", *(P + 2));
  // Output: 34 (A[2])

  printf("%p\n", &P + 1);
  // Output: Address qui suit celle de P

  printf("%p\n", &A[4] - 3);
  // Output: Adresse de 23 (A+4-3=A+1=&A[1])

  printf("%p\n", A + 3);
  // Output: Address of 45 (&A[3])

  printf("%d\n", &A[7] - P);
  // Output: 7

  printf("%p\n", P + (*P - 10));
  // Output: address of 34 (A + (12 - 10) = A + 2)

  printf("%d\n", *(P + *(P + 8) - A[7]));
  // Output: 23

  return 0;
}
