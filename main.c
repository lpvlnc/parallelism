#include <stdio.h>
#include <stdlib.h>
#include <omp.h>

#ifndef TYPE
#define TYPE long long
#endif

int main(int argc, char *argv[]) 
{
    int N = (argc > 1) ? atoi(argv[1]) : 512; 
    TYPE **A, **B, **C;
    int i, j, k;

    A = (TYPE**) malloc(N * sizeof(TYPE*));
    B = (TYPE**) malloc(N * sizeof(TYPE*));
    C = (TYPE**) malloc(N * sizeof(TYPE*));

    for (i = 0; i < N; i++) 
    {
        A[i] = (TYPE*) malloc(N * sizeof(TYPE));
        B[i] = (TYPE*) malloc(N * sizeof(TYPE));
        C[i] = (TYPE*) malloc(N * sizeof(TYPE));
    }

    for (i = 0; i < N; i++) 
    {
        for (j = 0; j < N; j++) 
        {
            A[i][j] = (TYPE)(i + j);
            B[i][j] = (TYPE)(i - j);
            C[i][j] = 0;
        }
    }
    
    double start = omp_get_wtime();

    #pragma omp parallel for schedule(runtime) private(j, k)
    for (i = 0; i < N; i++) 
    {
        for (j = 0; j < N; j++) 
        {
            TYPE soma = 0;
            for (k = 0; k < N; k++) 
            {
                soma += A[i][k] * B[k][j];
            }
            C[i][j] = soma;
        }
    }

    double end = omp_get_wtime();
    
    // print the time (this will be captured by the python script)
    printf("%f\n", end - start);

    for (i = 0; i < N; i++)
    {
        free(A[i]);
        free(B[i]);
        free(C[i]);
    }

    free(A);
    free(B);
    free(C);
    
    return 0;
}