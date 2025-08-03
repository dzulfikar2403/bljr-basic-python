# direkomendasikan menggunakan with agar tidak perlu close manual 
print('\n',3*'=','write file dengan with',3*'=')

with open('text.json',mode='w') as file:
    print(file.write('{"hello": "world"}'))

with open('text.json',mode='r') as fileR:
    arr = list(fileR.read().split('},'))
    # print(list(arr))
    with open('text.json',mode='w') as file:
        arr.append('{"world": "hello"}')
        file.write(str(arr))


# mode w untuk buat file, jika sudah ada akan overwrite isi file
# mode a untuk append file yang sudah ada

# membingungkan 