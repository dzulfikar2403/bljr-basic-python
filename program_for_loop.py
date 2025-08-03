# program sederhama make for,list,range

program = []
tech = []

banyak_data = int(input('berapa banyak data ?'))

for i in range(0,banyak_data):
    nama_program = input(f'{i}~nama program: ')
    tech_stack = input(f'{i}~tech stack ? (beri , tiap stacknya) \n')

    program.append(nama_program)
    tech.append(tech_stack.split(','))

print('========')

for i in range(0,len(program)):
    each_program = program[i]
    each_tech_program = tech[i]
    print(each_program)
    print(each_tech_program)

