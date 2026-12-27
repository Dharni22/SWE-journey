s = "hello world"
a=s[0:5]      # 'hello'
b=s[6:]       # 'world'
c=s[:5]       # 'hello'
d=s[-5:]      # 'world'
e=s[::-1]     # 'dlrow olleh'  ← you've used this
f=s[::2]      # 'hlowrd'


print(s[5:2])


name = "Dharni"
day = 9
print(f"{name} is on day {day}")        # Dharni is on day 9
print(f"{day * 2}")                     # 18 — any expression
print(f"{3.14159:.2f}")                 # 3.14 — formatting
print(f"{name=}")                       # name='Dharni' — great for debugging



assert slugify("Hello") == "hello"
assert 1 + 1 == 2, "maths is broken"