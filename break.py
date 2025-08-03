# break digunakan untuk menghentikan looping



while True: # break kalo sisa bagi = 5
    data = int(input('input val: '))
    
    if data % 5 == 0:
        break

    print(data)

for i in range(0,100): # break kalo ganjil
    if i % 2 == 1:
        break

    print(i)