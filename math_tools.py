# math tools
def add(a,b):
    return a + b

def multiply(a,b):
    return a * b

def subtract(a,b):
    return a - b

def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)




def add_complex(z1, z2):
    return z1 + z2

def subtract_complex(z1, z2):
    return z1 - z2

def multiply_complex(z1, z2):
    return z1 * z2

def divide_complex(z1, z2):
    if z2 == 0:
        raise ValueError("Cannot divide by zero")
    return z1 / z2