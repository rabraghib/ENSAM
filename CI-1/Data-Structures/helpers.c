#include "myLibrary.h"

int factorial(int n)
{
    int i, f;
    f = 1;
    for (i = 1; i <= n; i++)
    {
        f = f * i;
    }
    return f;
}

void swap(int *a, int *b)
{
    int temp = *a;
    *a = *b;
    *b = temp;
}

void printArray(int *arr, int size)
{
    int i;
    for (i = 0; i < size; i++) {
        printf("%d ", arr[i]);
    }
    printf("\n");
}