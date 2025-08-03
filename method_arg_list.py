# list arguments untuk parameter dinamis. sama seperti di js, hanya beda penullisan
# list arguments biasakan di define paling akhir, jika menggunakan static param

def plusDynamicParams(y,*dynamicParam):
    total = 0
    for i in dynamicParam:
        total += i
    print(f'total static params : {y}')
    print(f'total dynamic params : {total}')
    print(f'type data dari list arg : {type(dynamicParam)}')

plusDynamicParams(10,80,10)