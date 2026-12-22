#include <stdio.h>
#include <math.h>

double armonica(int n){

    double somma = 0;
    int i = 1;

    for(i=1; i<=n; i++)
        somma += 1.0/i;

    return somma;
}
