#include <stdio.h>

int main(void)
{
    int numbers[] = {1, 2, 3, 4};
    int sum = 0;
    int i;
    double average;

    for (i = 0; i < 4; i++)
        sum += numbers[i];

    average = sum / 4.0;
    printf("Average: %.2f\n", average);
    return (0);
}
