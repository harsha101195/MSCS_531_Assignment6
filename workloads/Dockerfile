FROM --platform=linux/amd64 gcc:12

WORKDIR /app

COPY daxpy.c .

RUN gcc -O2 -static -pthread daxpy.c -o daxpy

CMD ["file", "daxpy"]