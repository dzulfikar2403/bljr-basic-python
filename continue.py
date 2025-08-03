# continue digunakan untuk skip process ketika looping, sehingga dilanjutkan ke process looping selanjutnya.

for i in range(0,100): 
    if i % 2 == 1:
        continue

    print(i)