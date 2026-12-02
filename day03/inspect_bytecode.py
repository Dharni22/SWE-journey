import dis

def greet(name):
    message = "Hello, " + name
    print(message)

dis.dis(greet)