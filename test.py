from mylist import MeraList
L = MeraList()

# append
L.append(10)
L.append(20)
L.append(30)
L.append(40)
L.append(50)

print("Initial:", L)

# len
print("Length:", len(L))

# indexing
print("L[0]:", L[0])
print("L[2]:", L[2])

# negative indexing
print("L[-1]:", L[-1])
print("L[-3]:", L[-3])

# slicing
print("L[1:4]:", L[1:4])
print("L[:3]:", L[:3])
print("L[2:]:", L[2:])
print("L[:-1]:", L[:-1])

# insert
L.insert(25, 2)
print("After insert(25,2):", L)

# find
print("Find 25:", L.find(25))
print("Find 999:", L.find(999))

# remove
L.remove(25)
print("After remove(25):", L)

# pop
print("Popped:", L.pop())
print("After pop:", L)

# min max sum
print("Min:", L.min())
print("Max:", L.max())
print("Sum:", L.sum())

# sort
L2 = MeraList()
L2.append(5)
L2.append(1)
L2.append(8)
L2.append(3)
L2.append(2)

print("\nUnsorted:", L2)
L2.sort()
print("Sorted:", L2)

# add
L3 = L + L2
print("\nL + L2:", L3)

# extend
L4 = MeraList()
L4.append(100)
L4.append(200)

print("\nBefore extend:", L4)
L4.extend(L2)
print("After extend:", L4)

# merge
L5 = L.merge(L2)
print("\nMerged and sorted:", L5)

# delete item
del L[1]
print("After del L[1]:", L)

# clear
L6 = MeraList()
L6.append(1)
L6.append(2)
L6.append(3)

print("\nBefore clear:", L6)
L6.clear()
print("After clear:", L6)
print("Length after clear:", len(L6))