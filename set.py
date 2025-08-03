# set adalah tipe data untuk menyimpan banyak data seperti list/tuple, serta isinya tidak bisa duplicate. 
# sama kayak set di js 

# list => []
# tuple => ()
# set => {}

nama = {'eko','eko','sumanto'}
job = {'makan','tidur'}

nama.add('eko')
nama.add('kurniawan') # add data set
nama.remove('eko') # remove data set, otherwise error

nama_job = nama.union(job) # # extend/merging set lain jadi 1 set 
print(nama_job)
 
nama_arr = list(nama) # agar urutannya constant, dan bisa diakses oleh index

print(nama_arr)

# sisanya cek docs, bisa di w3schools