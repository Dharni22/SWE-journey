# # 1
# a = 5
# b = a
# b = b + 1
# print(a, b)

# # 2
# a = [1, 2, 3]
# b = a
# b.append(4)
# print(a, b)

# # 3
# a = [1, 2, 3]
# b = a
# b = b + [4]
# print(a, b)

# # 4
# a = "hello"
# b = a
# b = b + " world"
# print(a, b)

# # 5
# a = {"x": 1}
# b = a
# b["y"] = 2
# print(a, b)

# # 6
# a = [1, 2, 3]
# b = a[:]

# b.append(4)
# print(a, b)





####step-3 


# a = [1, 2, 3]
# b = a
# print(id(a) == id(b))     # ?

# b.append(4)
# print(id(b))              # same as before, or different?

# b = b + [5]
# print(id(b))              # now?





###3.1
# a = [1, 2, 3]
# b = a
# print("same object?", id(a) == id(b))

# before = id(b)
# b.append(4)
# print("after append, id changed?", id(b) != before)

# before = id(b)
# b = b + [5]
# print("after b + [5], id changed?", id(b) != before)
# print("still same object as a?", id(a) == id(b))



###step-4

# a = [[1, 2], [3, 4]]
# b = a[:]
# b[0].append(99)
# print(a)
# print(b)



##sample
# a = [1, 2, 3]
# b=a[:]
# print(id(a))
# print(id(b))

##step - 5
# a = [[1, 2], [3, 4]]
# b = a[:]
# print(id(a) == id(b))        # False — different outer lists
# print(id(a[0]) == id(b[0]))  # True  — SAME inner list


# import copy
# b = copy.deepcopy(a)
# b[0].append(99)
# print(a)    # [[1, 2], [3, 4]]  — untouched
# print(b)    # [[1, 2, 99], [3, 4]]



#step - 6
# grid = [[0] * 3] * 3     # looks like a 3x3 grid
# grid[0][0] = 1
# print(grid)              # [[1,0,0], [1,0,0], [1,0,0]]  ← all three rows!

# grid = [[0] * 3 for _ in range(3)]
# print(grid)
# print(id(grid[0][0]) == id(grid[1][0]))   # True
# print(id(grid[1]) == id(grid[2]))   # True



# grid = [[0] * 3] * 3
# print(id(grid[0][0]) == id(grid[1][0]))   # True
# print(id(grid[1]) == id(grid[2]))   # True

# a=[1,2]*3
# print(a)