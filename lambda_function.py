# lambda function / anonymous function pada dasarnya function biasa, 
# tetapi tidak bisa kompleks. 
# ============================
# biasanya digunakan sebagai temporary function pada operasi yang membutuhkan key function
 
list_data = [1,2,3,4,5,6,6,7,8,9,10]
cars = [
  {'car': 'Ford', 'year': 2005},
  {'car': 'Mitsubishi', 'year': 2000},
  {'car': 'BMW', 'year': 2019},
  {'car': 'VW', 'year': 2011}
]

# map(funcKey,iteration)
list_map = list(map(lambda el: el > 5,list_data)) # x adalah parameter each element
print(f'list_map: {list_map}')

# filter(funcKey,iteration)
list_filter = list(filter(lambda el: el % 2 == 0, list_data)) # el adalah parameter each element
print(f'list_filter: {list_filter}')

# sorted(iteration,funcKey,reversed)
cars_filter = sorted(list(filter(lambda el: el['year'] > 2010, cars)), key=lambda el: el['year']) # el adalah parameter each element
print(f'cars_filter: {cars_filter}')

# better menggunakan sorted, dibanding func sort bawaan dari list. 
cars_sort = sorted(cars,reverse=True,key=lambda el: len(el['car'])) # sort by length property car, sort desc
print(f'cars_sort: {cars_sort}')
