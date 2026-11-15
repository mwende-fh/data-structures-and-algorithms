// Sum of the firstN natural numbers [5]
#include <stdio.h>
int sum(int n) {
    if (n == 0) 
        return 0;
    else 
        return n + sum(n - 1);
    
}

int main() {
    int n;
    printf("Enter a number: ");
    scanf("%d", &n);
    printf("Sum of first %d natural numbers is: %d\n", n, sum(n));
    return 0;
}


//Factorial of a number [5]
long long factorial(int n) {
    if (n == 0 || n == 1) 
        return 1;
    else 
        return n * factorial(n - 1);
}

int main() {
    int n;
    printf("Enter a number: ");
    scanf("%d", &n);
    if (n < 0) 
        printf("Factorial is not defined for negative numbers.\n");
    else 
        printf("Factorial of %d is: %lld\n", n, factorial(n));
    return 0;
    
}


//Nth term of Fibonacci series [5]
#include <stdio.h>

int fib(int n) {
    if (n == 1)  
        return 0;
    else if (n == 2) 
        return 1;
    else 
        return fib(n - 1) + fib(n - 2);
}

int main() {
    int n;
    printf("Enter N: ");
    scanf("%d", &n);
    printf("The %dth term of the Fibonacci series is: %d\n", n, fib(n));
    return 0;
}

// N term of Fibonacci series [5]
#include <stdio.h>

int fib(int n) {
    if (n == 1)  
        return 0;
    else if (n == 2) 
        return 1;
    else 
        return fib(n - 1) + fib(n - 2);
}

int main() {
    int n, i;
    printf("Enter number of terms: ");
    scanf("%d", &n);
    for (i = 1; i <= n; i++) {
        printf("%d ", fib(i));
    }
    printf("\n");
    return 0;
    
}


