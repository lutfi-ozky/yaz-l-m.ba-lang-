name='ahmet' #string - str  yazısal ifade
age=34 #integer - int  matematiksel tam sayı ifade
weight=72.5 #float  ondalık sayı
comp=2j #complex  karmaşık sayılar

print(type(name))
print(type(age))
print(type(weight))
print(type(comp))

my_list=['apple','grape','cherry','watermelon','lemon','banana'] #list data type
print(type(my_list))
print(my_list)

my_tuple=('red','blue','white','black','pink','orange') #tuple data type
print(type(my_tuple))
print(my_tuple)

my_range=range(7) #range data type 0-1-2-3-4-5-6
print(type(my_range))
print(my_range)  #aralığı belirtir
print(*my_range) #sayıları teker teker sayar

my_dict={'name':'ahmet','age':34}#dictionary data type
print(type(my_dict))
print(my_dict)

my_set={ 'apple', 'grape', 'cherry'}#set data type
print(type(my_set))
print(my_set)

my_frozen_set={ 'apple', 'grape', 'cherry'}#frozenset data type
print(type(my_frozen_set))
print(my_frozen_set)