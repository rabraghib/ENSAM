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