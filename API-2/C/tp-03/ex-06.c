#include <stdio.h>

void triangle() {
  for (int i = 0; i < 7; i++) {
    for (int j = 0; j < 7 - i; j++) {
      printf(" ");
    }
    if (i == 0) {
      printf("*\n");
    } else {
      printf("*");
      for (int j = 0; j < 2 * i - 1; j++) {
        printf("o");
      }
      printf("*\n");
    }
  }
  for (int i = 0; i < 15; i++) {
    printf("*");
  }
}

int main() {
  triangle();
  return 0;
}