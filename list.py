nama = []
job = ['masak','lari']

nama.append('lawih')
nama.append('kayay')
nama.append(40)

# nama.clear() # clear list
# nama.count(40) # count element muncul dalam list
# nama.index('lawih') # return index pertama berdasarkan element  
# nama.insert(1,'bayu') # insert new value to specified index position
# nama.pop(0) # delete elemeent by index position, defaultValue -1
# nama.remove('lawih') # remove element pertama yang match dengan params
# nama.reverse() # reverse order list
# nama.sort() # sort list, default asc. pastikan semua element 1 tipe data (biar ga error). cek docs untuk penjelasan params
nama.extend(job) # extend/merging list lain jadi 1 list 
x = nama.copy() # copy list

nama,name2,age,*tak = tuple(x.copy()) # destructure list

# print(f'length = {len(x)}')
print(tak)