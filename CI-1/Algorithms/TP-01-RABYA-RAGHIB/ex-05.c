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
