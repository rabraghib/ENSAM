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