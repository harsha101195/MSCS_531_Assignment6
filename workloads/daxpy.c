
#include <pthread.h>
#include <stdio.h>

#define N 10000000

double a = 2.0;
double x[N], y[N];

void* daxpy_thread(void* arg) {
    int start = *(int*)arg;
    int end = start + N/4;

    for (int i = start; i < end; i++) {
        double temp = x[i];

        for (int j = 0; j < 100; j++) {
            temp = temp * 1.0001 + 0.0001;
        }

        y[i] = a * temp + y[i];
    }

    return NULL;
}

int main() {
    pthread_t threads[4];
    int ids[4] = {0, N/4, N/2, 3*N/4};

    for (int i = 0; i < 4; i++) {
        pthread_create(&threads[i], NULL, daxpy_thread, &ids[i]);
    }

    for (int i = 0; i < 4; i++) {
        pthread_join(threads[i], NULL);
    }

    printf("Done\n");
    return 0;
}
