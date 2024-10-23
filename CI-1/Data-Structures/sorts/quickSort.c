#include "quickSort.h"

#include "../myLibrary.h"

int partition(int *arr, const int l, const int r)
{
    int pivot = arr[r];
    int i = l - 1, j;
    for (j = l; j <= r - 1; j++) {
        if (arr[j] <= pivot) {
            i++;
            swap(arr + i, arr + j);
        }

    }
    i++;
    swap(arr + i, arr + r);
    return i;
}

void quickSort(int *arr, int l, int r)
{
    if (r-l <= 0) return;
    const int pivotIndex = partition(arr, l, r);
    quickSort(arr, l, pivotIndex-1);
    quickSort(arr, pivotIndex + 1, r);
}
