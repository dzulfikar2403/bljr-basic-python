# - package adalah folder yang berisi kumpulan module-module.
# - module adalah file yang berisi kumpulan variable atau fungsi.

# - file __init__.py adalah file yang akan dieksekusi saat diimport. biasanya digunakan untuk chaining import pada package yang kita buat.

import sains

print(f'sum : {sains.matematika.basic.tambah(10,2)}')
# print(f'gaya: {sains.pisika.gaya(10,2)}')