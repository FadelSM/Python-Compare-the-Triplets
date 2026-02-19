import numpy

# 1. Baca nilai N (dimensi matriks N x N)
n = int(input())

# 2. Baca elemen matriks A
a = []
for _ in range(n):
    a.append(list(map(int, input().split())))
a = numpy.array(a)

# 3. Baca elemen matriks B
b = []
for _ in range(n):
    b.append(list(map(int, input().split())))
b = numpy.array(b)

# 4. Hitung perkalian matriks menggunakan numpy.dot
# Untuk array 2D, ini adalah matrix multiplication
print(numpy.dot(a, b))
