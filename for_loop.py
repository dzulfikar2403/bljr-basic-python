
cars = ['suzuki','hyundai','toyota'] 
cars.append('VW')
cars.append('tesla')
cars.append('BYD')

motor = 'nmax'

# for eachCar in cars:
#     print(f'merk mobil: {eachCar}')

for el in motor:
    print(el)

for i in range(5): #stop di 5, dengan step default 1
    print('*'*(i+1))

# *
# **
# ***
# ****
# *****

for i in range(5,0,-1): #dimulai dari 5, stop di 0, dengan step -1
    print('*'*(i))

# *****
# ****
# ***
# **
# *