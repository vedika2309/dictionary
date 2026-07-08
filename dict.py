# empty dictionary
my_dict={}

# dictionary with integer keys
my_dict ={1: 'apple', 2: 'ball'}

# dictionary with mixed keys
my_dict = {'name': "john", 1:[2, 4, 3]}

my_dict = {'name':'Jack', 'age':26}

# output jack
print(my_dict['name'])
print(my_dict.get('age'))

# update value
my_dict['age'] = 27
print (my_dict)

# add items
my_dict['address'] = 'downtown'
print(my_dict)

#access a particular element
print("Address:", my_dict.get('address'))

# remove all the elements
my_dict.clear()
print(my_dict)