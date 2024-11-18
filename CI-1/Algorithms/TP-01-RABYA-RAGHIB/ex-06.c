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
