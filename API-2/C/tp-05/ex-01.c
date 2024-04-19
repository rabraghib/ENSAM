#include <stdio.h>
#include <string.h>

int main(void) {
  char line[200];
  int length, i, count;
  printf("Enter la line: ");
  gets(line);
  length = strlen(line);
  count = 0;
  for (i = 0; i < length; i++) {
    if (line[i] == 'e') {
      count++;
    }
  }
  printf("The length of the line is: %d\n", length);
  printf("The number of 'e' accured in the line is: %d\n", count);
  printf("The line in reverse is: ");
  for (i = length - 1; i >= 0; i--) {
    printf("%c", line[i]);
  }
  printf("\n");
  return 0;
}
