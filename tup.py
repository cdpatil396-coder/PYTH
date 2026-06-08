print("Tuple")
t1 = ('Chetan',100,60.4,'yash')
t2 = ('Sanjay',10)

print(t1)
print(t1[:1])
print(t1[2:])
print(t1[1])

print("Dictionary")
dictionary={'name':'Chetan','id':100,'dept':'it'}
print(dictionary)
print(list(dictionary.keys()))
print(list(dictionary.values()))
print(dictionary.items())

print("Set")
a={3,5,3,2,6}
print("a=",a)
print(type(a))

print("IMPLICIT TYPE CONVERSION")
a=10
b=2.5
c=a+b
print(c)
print(type(c))

print("EXPLICIT TYPE CONVERSION")
n = 100
s = str(n)
print("string is:",s)
print(type(s))
