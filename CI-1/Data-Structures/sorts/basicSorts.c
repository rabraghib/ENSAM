#include "basicSorts.h"

void selectionSort(int arr[], int n)
{
    int i, j, min;
    for (i = 0; i < n; i++) {
        min = i;
        for (j = i + 1; j < n; j++) {
            if (arr[min] > arr[j]) {
                min = j;
            }
        }
        swap(i + arr, arr + min);
    }
}

void bubbleSort(int arr[], int n)
{
    int i, j;
    for (i = 0; i < n; i++) {
        for (j = 0; j < n - 1; j++) {
            if (arr[j] > arr[j + 1]) {
                swap(arr + j, arr + j + 1);
            }
        }
    }
}

void insertionSort(int arr[], int n)
{
    int i, j, val;
    for (i = 1; i < n; i++) {
        val = arr[i];
        j = i - 1;
        while (j >= 0 && arr[j] > val) {
            arr[j + 1] = arr[j];
            j = j - 1;
        }
        arr[j + 1] = val;
    }
}
