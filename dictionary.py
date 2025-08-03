mobil = {'merk':'Tesla','created_by':'china','original':True}

merk = mobil['merk']

mobil['pendatang'] = True # add element
del mobil['pendatang'] # delete element

print(merk)

for key in mobil:
    value = mobil[key]
    print(value)

for val in mobil.values():
    print(val)

for key,val in mobil.items(): # mengembalikan tuple yang berisi key,value, mirip Object.entries() di js
    print(f'{key}:{val}')
    