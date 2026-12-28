def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    if b==0:
        raise ValueError("cannot divide by zero")

    return a/b

a = add(2,4)
s = subtract(4,3)
m = multiply(4, 3)
d = divide(5,3)

print(a)
print(s)
print(m)
print(d)