a = input("enter a is a number")
b = input("enter 2nd number")
print(float(a) + float(b))

print("user enter", a)


a = 12
print(type(a))

a = "12"
print(str(a))

print("-------list---------")

a = [1, 2, 3, 4, 5]
print(type(a))
data = ["hello", 1, True, 1.5]
print(data)

print(data[0])
print(data[-1])


print(len(data))


teachers = ["shreya", "ishita", "iuc", "dze", "supu", "manisha", "jina"]
print(teachers[1:5])
print(teachers[1:])
print(teachers[:5])
print(teachers[:])


a = [1, 2, 3, 4, 5]
a[0] = 100
print(a)

# append
a = [1, 2, 3]
a.append(5)
print(a)


item = []
item.append(12)
item.append(13)

print(item)

# insert
teachers = ["ishita", "iuc", "dze", "supu", "manisha", "jina"]
teachers.insert(1, "chadani")
print(teachers)
teachers.insert(100, "jina")
print(teachers)

# extend
a = [1, 2, 3]
b = [44, 5, 6]
# [1,2,3,44,5,6]
b.extend(a)
a.extend(b)
print(a)
print(b)

# concat
a = [1, 2, 3]
b = [44, 5, 6]
c = a + b
print(c)
print(a, b)

# del
data = [1, 2, 3, 44, 5, 6]
del data[0]

print(data)

# pop
remove_data = data.pop()
print(data)
print(remove_data)

# item=[]
# item.pop()
print(item)
# remove
a = [1, 2, 3, 44, 5, 6]
a.remove(44)
# a.remove(20)error case
a = [1, 2, 3, 44, 5, 6]
a.remove(2)


print(a)

# clear
data = [1, 2, 3, 44, 5, 6]
data.clear()
print(data)

b = [1, 2, 3, 44, 5, 6]
print(len(b))
print(b[4], [1])
item = b[4]
print(item[1])

a =[1,2,3,4]
print(a)
