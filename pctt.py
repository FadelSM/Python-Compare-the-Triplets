def compareTriplets(a, b):
    # Inisialisasi skor Alice dan Bob
    alice_score = 0
    bob_score = 0
    
    # Karena panjangnya selalu 3, kita loop dari indeks 0 sampai 2
    for i in range(3):
        if a[i] > b[i]:
            alice_score += 1
        elif a[i] < b[i]:
            bob_score += 1
        # Jika sama (a[i] == b[i]), tidak ada poin yang ditambahkan
            
    # Kembalikan hasil dalam bentuk list [skor_alice, skor_bob]
    return [alice_score, bob_score]

# Contoh pemanggilan (untuk pengujian lokal)
if __name__ == '__main__':
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    result = compareTriplets(a, b)
    print(*(result))
