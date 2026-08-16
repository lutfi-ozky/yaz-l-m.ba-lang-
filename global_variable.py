#global variable
text='marvelous' #hem function içinde hem de function dışında kullanılabilir

def myfunction():
    print('python is '+text)

myfunction()
print('python is '+text)


def myfunc():
    text='fantastic' #function içinde tanımlanmış yerel değişken
    print('python is '+text)

myfunc()

def myfunc2():
    global x
    x='good'

myfunc2()
print('python is '+x)