# range(angkaAwal,angkaAkhir,step)

negative = range(10,0,-2) # dimulai dari 10, berhenti di 0, dengan step -2
positive = range(0,2,1) # dimulai dari 0, berhenti di 2, dengan step 1

for n in negative:    
    print(f'negative: {n}')

print('=======')

for n in positive:    
    print(f'positive: {n}')

print('=======')

# example
for i in range(1,6,1): #dimulai dari 1, stop di 6, dengan step 1
    print('*'*(i))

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