#include <stdio.h>
#include <string.h>

void exo1() {
    char s[200];
    int len, i, j;
    printf("Donner une chaine de charachter: ");
    scanf("%s", s);

    len = strlen(s);
    for(i=0; i<len; i++) {
        if(s[i] == 'e' && i < len-1 && s[i+1] == 'e') {
            len--;
            for(j=i; j<len; j++) {
                s[j] = s[j+1];
            }
            s[len] = '\0';
        }
    }

    printf("Result: %s\n", s);
}

void exo2() {
    int N, r, Sp = 0, Si = 0, posPair = 1;
    printf("Donner N: ");
    scanf("%d", &N);

    while(N != 0) {
        r = N % 10;
        N = N/10;
        if (posPair == 1) {
            Sp += r;
            posPair = 0;
        } else {
            Si += r;
            posPair = 1;
        }
    }

    if (posPair == 0) {
        Sp = Sp + Si;
        Si = Sp - Si;
        Sp = Sp - Si;
    }


    printf("Sp=%d \t Si=%d\n", Sp, Si);

}

void compresser(char* ch, char* ch_compress) {
    int len = strlen(ch), i, j=1;
    ch_compress[0] = ch[0];
    for (i = 1; i < len; i++) {
        if (ch[i] != ch_compress[j-1]) {
            ch_compress[j] = ch[i];
            j++;
        }
    }
    ch_compress[j] = '\0';
}

void occurrence(char* ch, char* ch_compress, int* occur) {
    int i=0, j=0;

    for (i = 0; i < strlen(ch_compress); i++) {
        occur[i] = 0;
    }

    i = 0;
    while(i < strlen(ch) && j < strlen(ch_compress)) {
        if(ch[i] == ch_compress[j]) {
            occur[j]++;
            i++;
        } else {
            j++;
        }
    }
}

void exo3() {
    char ch[255];
    char ch_compress[255];
    int occur[255], i;

    printf("Donner une chaine de charachter: ");
    scanf("%s", ch);

    compresser(ch, ch_compress);
    printf("ch_compress: %s\n\n", ch_compress);

    occurrence(ch, ch_compress, occur);

    for(i = 0; i < strlen(ch_compress); i++) {
        printf("occur[%d] = %d\n", i, occur[i]);
    }
}

int main() {

    printf("Exercice 1:--------------------------\n");
    exo1();
    printf("Exercice 2:--------------------------\n");
    exo2();
    printf("Exercice 3:--------------------------\n");
    exo3();

    return 0;
}
