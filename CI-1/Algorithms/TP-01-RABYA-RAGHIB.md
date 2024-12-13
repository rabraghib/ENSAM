## TP 01 - Partie 02

### Exercice 4 - Langage C

```c
#include <stdio.h>
#include <string.h>

// Ex04 - 01
void splitPosNeg(int T[], int N, int TPOS[], int* nbrPos, int TNEG[], int* nbrNeg) {
    *nbrPos = 0;
    *nbrNeg = 0;
    for (int i = 0; i < N; i++) {
        if (T[i] > 0) {
            TPOS[(*nbrPos)++] = T[i];
        } else if (T[i] < 0) {
            TNEG[(*nbrNeg)++] = T[i];
        }
    }
}

// Ex04 - 02
int Som_Chiff(int n) {
    int sum = 0;
    while (n != 0) {
        sum += n%10;
        n = n / 10;
    }
    return sum;
}

int Som_Chiff_Rec(int n) {
    if (n == 0) return 0;
    return n % 10 + Som_Chiff_Rec(n/10);
}

// Ex04 - 03
void Decal_lettre_chaine(char* ch, int l, int n, char* chd) {
    int i;
    for (i = 0; i < l; i++) {
        int newIdx = (i + n) % l;
        chd[newIdx] = ch[i];
    }
    chd[i] = '\0';
}

// Ex04 - 04
int nbrOccurrences(int list[], int N, int element) {
    if (N == 0) return 0;
    return (list[N-1] == element) + nbrOccurrences(list, N-1, element);
}

// Ex04 - 05 - a
void SED(char str[], char result[]) {
    int i = 0, j = 0;
    while (str[i] == ' ') i++;
    while (str[i] != '\0') result[j++] = str[i++];
    result[j] = '\0';
}

// Ex04 - 05 - b
void SEDR(char str[], int i, char result[], int* j) {
    if (str[i] == '\0') {
        result[*j] = '\0';
        return;
    }
    if (*j > 0 || str[i] != ' ') result[(*j)++] = str[i];
    SEDR(str, i + 1, result, j);
}

// Ex04 - 05 - c
void SEF(char str[], char result[]) {
    int end = 0, i = 0;
    while (str[i] != '\0') {
        if (str[i] != ' ') end = i;
        i++;
    }
    for (int j = 0; j <= end; j++) result[j] = str[j];
    result[end + 1] = '\0';
}

// Ex04 - 05 - d
void SEDF(char str[], char result[]) {
    char temp[1000];
    SED(str, result);
    SEF(temp, result);
}

// Ex04 - 06
int isPalindrome(char str[], int start, int end) {
    if (start >= end) return 1;
    if (str[start] != str[end]) return 0;
    return isPalindrome(str, start + 1, end - 1);
}


int main() {
    printf("Ex04 - 02 ---------------------------------------------------\n");
    int n;
    printf("Donner un entier: ");
    scanf("%d", &n);

    printf("Somme chiffres = %d\n", Som_Chiff(n));
    printf("Somme chiffres (rec) = %d\n", Som_Chiff(n));

    printf("Ex04 - 03 ---------------------------------------------------\n");
    char ch[100];
    char chd[100];
    printf("Donner chaine: ");
    gets(ch);
    printf("Nbre de position de decalage: ");
    scanf("%d", &n);

    Decal_lettre_chaine(ch, strlen(ch), n, chd);
    printf("CHD = %s", chd);
}
```

### Exercice 4 - Python

```py
# Ex04 - 01
def splitPosNeg(T, N):
    TPOS = [x for x in T if x > 0]
    TNEG = [x for x in T if x < 0]
    return TPOS, TNEG

# Ex04 - 02
def Som_Chiff(n):
    return sum(int(digit) for digit in str(abs(n)))

def Som_Chiff_Rec(n):
    if n == 0:
        return 0
    return abs(n % 10) + Som_Chiff_Rec(n // 10)

# Ex04 - 03
def Decal_lettre_chaine(ch, l, n):
    n %= l
    return ch[n:] + ch[:n]

# Ex04 - 04
def nbrOccurrences(lst, N, el):
    if N == 0:
        return 0
    return (lst[N - 1] == el) + nbrOccurrences(lst, N - 1, el)

# Ex04 - 05
def SED(txt):
    return txt.lstrip()

def SEF(txt):
    return txt.rstrip()

def SEDF(txt):
    return txt.strip()

# Ex04 - 06
def isPalindrome(txt, start, end):
    if start >= end:
        return True
    if txt[start] != txt[end]:
        return False
    return isPalindrome(txt, start + 1, end - 1)

# Ex04 - 01
print("\nEx04 - 01")
T = [-5, 3, 0, -2, 7, -1, 4]
TPOS, TNEG = splitPosNeg(T, len(T))
print("List:", T)
print("Positive:", TPOS)
print("Negative:", TNEG)

# Ex04 - 02
print("\nEx04 - 02:")
n = 12345
print(f"Sum of digits of {n}: {Som_Chiff(n)}")
print(f"Sum of digits of {n} (rec): {Som_Chiff_Rec(n)}")

# Ex04 - 03
print("\nEx04 - 03")
ch = "abcdef"
n = 2
print(f"Original: {ch}, Decal par {n}: {Decal_lettre_chaine(ch, len(ch), n)}")

# Ex04 - 04
print("\nEx04 - 04")
lst = [1, 2, 3, 2, 4, 2, 5]
el = 2
print(f"Nbr occurrences de {el} dans {lst}: {nbrOccurrences(lst, len(lst), el)}")

# Ex04 - 05
print("\nEx04 - 05")
text = "   Hello, World!   "
print(f"Original: '{text}'")
print(f"SED(text): '{SED(text)}'")
print(f"SEF(text): '{SEF(text)}'")
print(f"SEDF(text): '{SEDF(text)}'")

# Ex04 - 06
print("\nEx04 - 06")
string = "madam"
print(f"'{string}' est palindrome? {isPalindrome(string, 0, len(string) - 1)}")

```

### Exercice 5 - Langage C

```c
#include <stdio.h>
#include <stdlib.h>

int TrPascal(const int N, int** MP) {
    for (int i = 0; i <= N; i++) {
        if (MP[i][0] != 1 || MP[i][i] != 1) return 0;
        for (int j = 1; j < i; j++) {
            if (MP[i][j] != MP[i-1][j-1] + MP[i-1][j]) return 0;
        }
    }
    return 1;
}

int main() {
    int N = 5;
    int MP_VALS[6][6] = {
        {1, 0, 0, 0, 0, 0},
        {1, 1, 0, 0, 0, 0},
        {1, 2, 1, 0, 0, 0},
        {1, 3, 3, 1, 0, 0},
        {1, 4, 6, 4, 1, 0},
        {1, 5, 10, 10, 5, 1}
    };

    // Convert int[][] to int**
    int** MP = (int**)malloc(6 * sizeof(int*));
    for (int i = 0; i < 6 ; i++) {
        MP[i] = MP_VALS[i];
    }

    printf("%d\n", TrPascal(N, MP));
    return 0;
}

```

### Exercice 5 - Python

```py
import numpy as np

def TrPascal(N, MP):
  for i in range(N + 1):
    if MP[i, 0] != 1 or MP[i, i] != 1:
      return 0
    for j in range(1, i):
      if MP[i, j] != MP[i - 1, j - 1] + MP[i - 1, j]:
        return 0
  return 1

MP = np.array([
  [1, 0, 0, 0, 0, 0],
  [1, 1, 0, 0, 0, 0],
  [1, 2, 1, 0, 0, 0],
  [1, 3, 3, 1, 0, 0],
  [1, 4, 6, 4, 1, 0],
  [1, 5, 10, 10, 5, 1]
])

print(TrPascal(MP.shape[0] - 1, MP))

```

### Exercice 6 - Langage C

```c
#include <stdio.h>
#include <stdlib.h>

// Ex 06 - a
int ANTISYM(int** M, int n) {
    for (int i = 0; i < n; i++) {
        for (int j = i; j < n; j++) {
            if (M[i][j] != -M[j][i]) {
                return 0;
            }
        }
    }
    return 1;
}

// Ex 06 - b
int isDiagonal(int** M, int n) {
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            if (i != j && M[i][j] != 0)
                return 0;
        }
    }
    return 1;
}

// Ex 06 - c
int HANKEL(int** M, int n) {
    for (int i = 1; i < n; i++) {
        for (int j = 1; j < n; j++) {
            if (M[i][j - 1] != M[i - 1][j])
                return 0;
        }
    }
    return 1;
}

int main() {
    int n = 5;
    int M_VALS[][5] = {
        {3, 7, -1, 2, 6},
        {7, -1, 2, 6, 18},
        {-1, 2, 6, 18, 4},
        {2, 6, 18, 4, -5},
        {6, 18, 4, -5, 125}
    };

    // Convert int[][] to int**
    int** M = (int**)malloc(5 * sizeof(int*));
    for (int i = 0; i < 5; i++) {
        M[i] = M_VALS[i];
    }

    printf("ANTISYM(M, n) = %d\n", ANTISYM(M, n));
    printf("isDiagonal(M, n) = %d\n", isDiagonal(M, n));
    printf("HANKEL(M, n) = %d\n", HANKEL(M, n));
    return 0;
}

```

### Exercice 6 - Python

```py
import numpy as np
import numpy as np

# Ex 6 - a
def ANTISYM(M):
    return np.all(np.equal(M.T, -M))

# Ex 06 - b
def is_diagonal(M):
    n = M.shape[0]
    return all(M[i, j] == 0 for i in range(n) for j in range(n) if i != j)

# Ex 06 - c
def HANKEL(M):
    n = M.shape[0]
    return all(M[i, j - 1] == M[i - 1, j] for i in range(1, n) for j in range(1, n))

M = np.array([[3, 7, -1, 2, 6],
              [7, -1, 2, 6, 18],
              [-1, 2, 6, 18, 4],
              [2, 6, 18, 4, -5],
              [6, 18, 4, -5, 125]])

print("ANTISYM(M) = ", ANTISYM(M))
print("is_diagonal(M) = ", is_diagonal(M))
print("HANKEL(M) = ", HANKEL(M))

```

### Exercice 7 - Langage C

```c
#include <stdio.h>

int prod_shift_iter(int N, int M) {
    if (N == 0 || M == 0) return 0;
    int result = 0;
    while (N > 0) {
      if (N % 2 == 1) result += M;
      M *= 2;
      N /= 2;
    }
    return result;
}

int prod_shift_rec(int N, int M) {
    if (N == 0 || M == 0) return 0;
    if (N == 1) return M;
    if (N % 2 == 0)
      return prod_shift_rec(N/2, M*2);
    return M + prod_shift_rec(N/2, M*2);
}


int main() {
    int N, M;

    printf("N=21, M=5: %d\n", prod_shift_iter(21, 5));
    printf("N=107, M=3: %d\n", prod_shift_iter(107, 3));
    printf("N=5, M=21: %d\n", prod_shift_iter(5, 21));

    printf("\nEnter N & M: ");
    scanf("%d %d", &N, &M);

    if (N < 0 || M < 0) {
      printf("Please enter positive integers only.\n");
    } else {
      if (M < N) {
        int temp = N;
        N = M;
        M = temp;
      }
      int result = prod_shift_iter(N, M);
      printf("Result: %d\n", result);
    }

    return 0;
}
```

### Exercice 7 - Python

```py
def prod_shift_iter(N, M):
  if N == 0 or M == 0:
    return 0

  result = 0
  while N > 0:
    if N % 2 == 1:
      result += M
    M *= 2
    N //= 2
  return result

def prod_shift_rec(N, M):
  if N == 0 or M == 0:
    return 0
  if N == 1:
    return M

  if N % 2 == 0:
    return prod_shift_rec(N//2, M*2)
  return M + prod_shift_rec(N//2, M*2)

print("Test cases from question 1:")
print(f"N=21, M=5: {prod_shift_iter(21, 5)}")
print(f"N=107, M=3: {prod_shift_iter(107, 3)}")
print(f"N=5, M=21: {prod_shift_iter(5, 21)}")

print()

N = int(input("Enter N: "))
M = int(input("Enter M: "))

if N < 0 or M < 0:
    print("Please enter positive integers only.")
else:
  if M < N:
    N, M = M, N
  print(f"Result: {prod_shift_iter(N, M)}")

```

### Exercice 8 - Langage C

```c
#include <stdio.h>
#include <string.h>
#include <ctype.h>
#include <stdlib.h>

int NPT(const char* TX) {
  if (TX == NULL || strlen(TX) == 0) return 0;

  int count = 0;
  for (int i = 0; TX[i] != '\0'; i++) {
    if (TX[i] == '.') count++;
  }
  return count;
}

int NMT(const char* TX) {
  if (TX == NULL || strlen(TX) == 0) return 0;

  int count = 0;
  int in_word = 0;

  for (int i = 0; TX[i] != '\0'; i++) {
    if (TX[i] == ' ' || TX[i] == '.') {
      if (in_word) {
        count++;
        in_word = 0;
      }
    } else if (!in_word) {
      in_word = 1;
    }
  }

  return count;
}

void Txt_Tab(const char* TX, char** TCH) {
  if (TX == NULL || strlen(TX) == 0) return;

  int start = 0;
  int sentence_idx = 0;
  int len = strlen(TX);

  for (int i = 0; i <= len; i++) {
    if (TX[i] == '.' || TX[i] == '\0') {
      int sentence_len = i - start + 1;
      TCH[sentence_idx] = (char*)malloc(sentence_len + 1);
      strncpy(TCH[sentence_idx], TX + start, sentence_len);
      TCH[sentence_idx][sentence_len] = '\0';

      while (i < len && (TX[i+1] == ' ' || TX[i+1] == '.')) i++;

      start = i + 1;
      sentence_idx++;
    }
  }
}

char* Inv_Txt(const char* TX) {
  if (TX == NULL) return NULL;

  int num_sentences = NPT(TX);
  if (num_sentences == 0) return strdup("");

  char** sentences = (char**)malloc(num_sentences * sizeof(char*));
  Txt_Tab(TX, sentences);

  int total_len = 0;
  for (int i = 0; i < num_sentences; i++) {
      total_len += strlen(sentences[i]) + 1;  // +1 for space
  }

  char* result = (char*)malloc(total_len + 1);
  result[0] = '\0';

  for (int i = num_sentences - 1; i >= 0; i--) {
      strcat(result, sentences[i]);
      if (i > 0) strcat(result, " ");
      free(sentences[i]);
  }

  free(sentences);
  return result;
}

```

### Exercice 8 - Python

```py
def NPT(TX: str) -> int:
  if not TX:
    return 0
  return TX.count('.')

def NMT(TX: str) -> int:
  if not TX:
    return 0
  words = [word for word in TX.replace('.', ' ').split(' ') if word]
  return len(words)

def Txt_Tab(TX: str) -> list:
  if not TX:
    return []
  sentences = [s.strip() for s in TX.split('.') if s.strip()]
  return sentences

def Inv_Txt(TX: str) -> str:
  if not TX:
    return ""

  sentences = Txt_Tab(TX)
  return '. '.join(reversed(sentences)) + '.'

test_text = "Aujourd'hui c'est l'examen d'Algorithmique. Bonne chance. Chacun pour soi et Dieu pour tous."

print(f"Number of sentences: {NPT(test_text)}")
print(f"Number of words: {NMT(test_text)}")

sentences = Txt_Tab(test_text)
print("\nSentences array:")
for i, sentence in enumerate(sentences):
  print(f"TCH[{i}] = \"{sentence}\"")

inverted = Inv_Txt(test_text)
print(f"\nInverted text:\n{inverted}")
```
