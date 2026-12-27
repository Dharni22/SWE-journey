# "Hello, World! 2026"   →   "hello-world-2026"

def slugify(text):
    lowered = text.lower()

    cleaned = ""
    for char in lowered:
        if char.isalnum() or char.isspace():
            cleaned += char

    words = cleaned.split()
    return "-".join(words)


assert slugify("Hello, World! 2026") == "hello-world-2026"
assert slugify("") == ""
assert slugify("   extra   spaces   ") == "extra-spaces"
assert slugify("ALL CAPS HERE") == "all-caps-here"
assert slugify("punctuation!!!") == "punctuation"
print("all tests passed")

