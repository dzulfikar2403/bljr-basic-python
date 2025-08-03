# method/fungsi pada dasarnya sama seperti di js
# jika butuh params, tinggal di set contohFunc(params) 
# program stock buku sederhana

buku = []

def show_menu():
    selected_input = int(input('''
        Pilih menu :
          [0] ~ show buku
          [1] ~ add buku
          [2] ~ edit buku
          [3] ~ delete buku
          [4] ~ exit \n
    '''));

    if selected_input == 0:
        print(show_buku())
    elif selected_input == 1:
        add_buku()
    elif selected_input == 2:
        edit_buku()
    elif selected_input == 3:
        delete_buku()
    elif selected_input == 4:
        exit()
    else:
        print('selected not found')


def show_buku():
    if len(buku) == 0:
        return 'buku masih kosong'
    else:
        return f'buku: {buku}'
    
def add_buku():
    data_input = input('input data buku : ')
    buku.append(data_input)

def edit_buku():
    print(show_buku())
    id_buku = int(input('input id buku: '))
    if id_buku < 0 or id_buku >= len(buku):
        print(f'buku dengan id {id_buku} tidak tersedia')
    else:
        buku_baru = input('input nama buku barunya: ')
        buku[id_buku] = buku_baru

def delete_buku():
    print(show_buku())
    selected_input = int(input('''
     [0] ~ hapus by id
     [1] ~ hapus by name
     [2] ~ exit \n
    '''))

    if selected_input == 0:
        id_buku = int(input('id buku: '))
        if id_buku < 0 or id_buku >= len(buku):
            print(f'buku dengan id {id_buku} tidak tersedia')
        else:
            buku.remove(buku[id_buku])
    elif selected_input == 1:
        nama_buku = input('nama buku: ')
        if nama_buku not in buku:
            print(f'buku dengan nama {nama_buku} tidak tersedia')
        else:
            buku.remove(nama_buku)
    elif selected_input == 2:
        exit()
    else:
        print('data ngk ketemu')

if __name__ == '__main__':
    while True:
        show_menu()