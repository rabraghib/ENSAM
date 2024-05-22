#include <stdio.h>

int isPremier(int n) {
  if (n < 2)
    return 0;

  for (int i = 2; i < n; i++) {
    if (n % i == 0) {
      return 0;
    }
  }

  return 1;
}

int compterpremier(int n) {
  int count = 0;
  for (int i = 2; i < n; i++) {
    if (isPremier(i) == 1) {
      count++;
    }
  }
  return count;
}

int main() {
  int n;
  scanf("%d", &n);

  printf("%d", compterpremier(n));

  return 0;
}
