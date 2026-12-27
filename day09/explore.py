s = "  Hello, World!  "

print(s.strip())
print(s.lower())
print(s.strip().split(","))
print("a b  c   d".split())
print("a b  c   d".split(" "))      # different! why?
print("-".join(["x", "y", "z"]))
print("hello"[::-1])
print("abc123".isalnum())
print("abc 123".isalnum())          # why False?