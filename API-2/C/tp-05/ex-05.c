#include <stdio.h>

int isSameLetter(char a, char b) {
  if (a >= 'a' && a <= 'z') {
    a -= 32;
  }
  if (b >= 'a' && b <= 'z') {
    b -= 32;
  }
  return a == b;
}

int is_palindrome(char *word) {
  int length = 0;
  while (word[length] != '\0') {
    length++;
  }
  for (int i = 0; i < length / 2; i++) {
    if (isSameLetter(word[i], word[length - i - 1]) == 0) {
      return 0;
    }
  }
  return 1;
}

int is_palindrome_phrase(char *phrase) {
  int length = 0;
  while (phrase[length] != '\0') {
    length++;
  }
  int i = 0;
  int j = length - 1;
  while (i < j) {
    while (phrase[i] == ' ') {
      i++;
    }
    while (phrase[j] == ' ') {
      j--;
    }
    if (isSameLetter(phrase[i], phrase[j]) == 0) {
      return 0;
    }
    i++;
    j--;
  }
  return 1;
}

int main(void) {
  char word[200];
  printf("Enter un mot: ");
  gets(word);
  if (is_palindrome(word)) {
    printf("Le mot est un palindrome.\n");
  } else {
    printf("Le mot n'est pas un palindrome.\n");
  }
  char phrase[200];
  printf("Enter une phrase: ");
  gets(phrase);
  if (is_palindrome_phrase(phrase)) {
    printf("La phrase est un palindrome.\n");
  } else {
    printf("La phrase n'est pas un palindrome.\n");
  }
  return 0;
}
