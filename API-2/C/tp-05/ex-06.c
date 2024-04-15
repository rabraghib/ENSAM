#include <ctype.h>
#include <stdio.h>

void crypter(char *message, int ordre) {
  int i = 0;
  while (message[i] != '\0') {
    if (islower(message[i])) {
      message[i] = (message[i] - 'a' + ordre) % 26 + 'a';
    } else if (isupper(message[i])) {
      message[i] = (message[i] - 'A' + ordre) % 26 + 'A';
    } else if (isdigit(message[i])) {
      message[i] = (message[i] - '0' + ordre) % 10 + '0';
    }
    i++;
  }
}

void decrypter(char *message, int ordre) { crypter(message, -ordre); }

int main(void) {
  char *message;
  printf("Enter un message: ");
  gets(message);
  int ordre;
  do {
    printf("Enter l'ordre: ");
    scanf("%d", &ordre);
  } while (ordre < 1 || ordre > 9);
  crypter(message, ordre);
  printf("Le message crypté est: ");
  puts(message);
  decrypter(message, ordre);
  printf("Le message décrypté est: ");
  puts(message);
  return 0;
}
