import operator

def sumParams(*angka):
    total = 0
    for i in angka:
        total += i
    return {'total': total,'angka':angka}

data = sumParams(20,10)

for el in data.values():
    print(el)
    
# print(data['total'])