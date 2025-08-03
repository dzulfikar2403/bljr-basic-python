import method # untuk import kesulurahan module/file (recommend)
from method import show_menu,add_buku # untuk specific import dari module/file (recommend)
from method import * # import seluruh isi dari module method (tidak recommend)

# print(__name__)
print(method.show_buku())