#include <stdio.h>

int inverse(int N) {
  int iN = 0;
  do {
    iN = iN * 10 + N % 10;
    N = N / 10;
  } while (N != 0);
  return iN;
}

int main() {
  int n;
  scanf("%d", &n);
  printf("%d", inverse(n));
  return 0;
}
