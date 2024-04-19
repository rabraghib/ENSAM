#include <stdio.h>
#include <string.h>

int main(void) {
  char CH[200];
  int ABC[26];
  int *PABC = ABC;
  char *PCH = CH;
  printf("Enter la line: ");
  gets(CH);
  while (PABC < ABC + 26) {
    *PABC = 0;
    PABC++;
  }
  while (*PCH != '\0') {
    if (*PCH >= 'a' && *PCH <= 'z') {
      ABC[*PCH - 'a']++;
    } else if (*PCH >= 'A' && *PCH <= 'Z') {
      ABC[*PCH - 'A']++;
    }
    PCH++;
  }
  PABC = ABC;
  while (PABC < ABC + 26) {
    if (*PABC > 0) {
      printf("%c: %d\n", 'a' + (PABC - ABC), *PABC);
    }
    PABC++;
  }
  return 0;
}
