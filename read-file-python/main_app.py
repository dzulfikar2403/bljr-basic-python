print(3*'=','membaca file',3*'=')

file_json = open('text.json',mode='r')

# print(file_json.readable()) #cek apakah file bisa di read
# print(file_json.read()) #baca seluruh isi file 
# print(file_json.readline()) #baca satu baris 
print(file_json.readlines()) #baca seluruh baris dan return sebagai list

file_json.close() # tiap open file harus di close



# direkomendasikan menggunakan with agar tidak perlu close manual 
print('\n',3*'=','membaca file dengan with',3*'=')

with open('text.json',mode='r') as file:
    print(file.read())
    print(f'apakah file sudah di close {file.closed}')
print(f'apakah file sudah di close {file.closed}')