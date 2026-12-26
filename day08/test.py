# a = [1, 2, 3]
# b = a
# print(a is b)
# print(id(a))    # some number
# print(id(b))    # the SAME number



# a = [10, 11]
# b = a
# b.append(12)
# print(a, b)


nums = [3, 1, 2]

nums.sort()              # mutates, returns None
print(nums)
sorted_nums = sorted(nums)   # returns a NEW sorted list, leaves nums alone
print(sorted_nums)


a = [10, 11]
b = a
b.append(a)       # appending a to itself!
print(b)

# Linked — mutation seen through both names
a = [10, 11]
b = a
b.append(12)          # no assignment; append returns None
print(a, b)           # [10, 11, 12] [10, 11, 12]

# Independent — slice made a copy before any change
a = [10, 11]
b = a[:]
b.append(12)
print(a, b)           # [10, 11] [10, 11, 12]

# Rebinding breaks the link even without a copy
a = [10, 11]
b = a
b = b + [12]          # new list, b points elsewhere
print(a, b)           # [10, 11] [10, 11, 12]
