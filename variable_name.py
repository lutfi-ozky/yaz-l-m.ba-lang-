#variable
x=7
age=25
toplam_hacim=1000

#variable rules
#bir variable adı bir harf veya alt çizgi ile başlamalıdır
__name__='ahmet'
name='ayşe'

#bir variable adı bir sayı ile başlayamaz
2name='ahmet' #bu yanlış bir değişken adıdır
name2='ayşe' #bu doğru bir değişken adıdır

#bir variable adı bir harf, sayı veya alt çizgi içerebilir
name_2='ahmet'
name?='ayşe' #bu yanlış bir değişken adıdır

#bir variable adı python anahtar kelimeleri ile aynı olamaz
if='ahmet' #bu yanlış bir değişken adıdır
break=ahmet #bu yanlış bir değişken adıdır

#camelCase
myVariableName='ahmet'
#upperCamelCase
MyVariableName='ahmet'
#snake_case
my_variable_name='ahmet'

#variable
x,y,z=1,2,3
print(x)
print(y)
print(z)

a=b=c='red'
print(a)
print(b)
print(c)

#variable unpacking
colors=['white','red','blue']
x,y,z=colors
print(x)
print(y)
print(z)