my_tuple = (1, 2, 3)
another_tuple = 1, 2, 3
single = (5,)
empty = ()
mixed = (1, "hello", 3.14, True)
fruits = ("apple", "banana", "cherry")
print(fruits[0:2])  # ("apple", "banana")
my_tuple = (1, 2, 3)
#my_tuple[0] = 5  # This raises an error!
numbers = (1, 2, 2, 3, 3, 3)
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
combined = tuple1 + tuple2  # (1, 2, 3, 4, 5, 6)
repeated = tuple1 * 2 
print(repeated)
print(len(tuple1))  # 3
numbers = (1, 2, 2,2, 3)
print(numbers.count(2))  # 2
print(numbers.index(3))  # 3
coordinates = (10, 20)
x, y = coordinates
print(x)  # 10
print(y)  # 20
numbers = (1, 2, 3, 4, 5)
first, *rest = numbers
print(first)  # 1
print(rest)   # [2, 3, 4, 5]