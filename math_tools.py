# math tools
def add(a,b):
    return a + b


def subtract(a,b):
    return a - b    

def multiply(a,b):
    return a * b

#hajar's modification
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

def conjugate_complex(z: complex) -> complex:
    """Returns the complex conjugate (flips the sign of the imaginary part)."""
    return z.conjugate()

def modulus_complex(z: complex) -> float:
    """Returns the magnitude (absolute value) |z|."""
    return abs(z)

def argument_complex(z: complex) -> float:
    """Returns the phase/angle (in radians) between -pi and pi."""
    return cmath.phase(z)

def polar_complex(z: complex) -> tuple[float, float]:
    """Converts rectangular form (a + bj) to polar form (r, phi)."""
    return cmath.polar(z)

def rect_complex(r: float, phi: float) -> complex:
    """Converts polar form (r, phi in radians) to rectangular form (a + bj)."""
    return cmath.rect(r, phi)

def power_complex(z: complex, n: complex | float) -> complex:
    """Raises z to the power n."""
    return z ** n

def sqrt_complex(z: complex) -> complex:
    """Returns the principal square root of z."""
    return cmath.sqrt(z)

def exp_complex(z: complex) -> complex:
    """Returns e^z."""
    return cmath.exp(z)

def log_complex(z: complex, base: complex | float = cmath.e) -> complex:
    """Returns the logarithm of z with the given base (default: natural log)."""
    if z == 0:
        raise ValueError("Logarithm is undefined for zero")
    return cmath.log(z, base)

def is_equal_complex(z1: complex, z2: complex, tol: float = 1e-9) -> bool:
    """Checks if two complex numbers are approximately equal."""
    return cmath.isclose(z1, z2, rel_tol=tol, abs_tol=tol)
    
def conjugate_complex(z: complex) -> complex:
    """Returns the complex conjugate (flips the sign of the imaginary part)."""
    return z.conjugate()

def modulus_complex(z: complex) -> float:
    """Returns the magnitude (absolute value) |z|."""
    return abs(z)

def argument_complex(z: complex) -> float:
    """Returns the phase/angle (in radians) between -pi and pi."""
    return cmath.phase(z)

def polar_complex(z: complex) -> tuple[float, float]:
    """Converts rectangular form (a + bj) to polar form (r, phi)."""
    return cmath.polar(z)

def rect_complex(r: float, phi: float) -> complex:
    """Converts polar form (r, phi in radians) to rectangular form (a + bj)."""
    return cmath.rect(r, phi)

def power_complex(z: complex, n: complex | float) -> complex:
    """Raises z to the power n."""
    return z ** n

def sqrt_complex(z: complex) -> complex:
    """Returns the principal square root of z."""
    return cmath.sqrt(z)

def exp_complex(z: complex) -> complex:
    """Returns e^z."""
    return cmath.exp(z)

def log_complex(z: complex, base: complex | float = cmath.e) -> complex:
    """Returns the logarithm of z with the given base (default: natural log)."""
    if z == 0:
        raise ValueError("Logarithm is undefined for zero")
    return cmath.log(z, base)

def is_equal_complex(z1: complex, z2: complex, tol: float = 1e-9) -> bool:
    """Checks if two complex numbers are approximately equal."""
    return cmath.isclose(z1, z2, rel_tol=tol, abs_tol=tol)

"comment: I have added some complex number operations to the math_tools.py file. These functions include addition, subtraction, multiplication, division, conjugate, modulus, argument, polar conversion, rectangular conversion, power, square root, exponential, logarithm, and equality check for complex numbers."

"end of comment"

def complex_operations():
    z1 = complex(3, 4)  # 3 + 4j
    z2 = complex(1, -2) # 1 - 2j

    print("z1:", z1)
    print("z2:", z2)
    print("Addition:", add_complex(z1, z2))
    print("Subtraction:", subtract_complex(z1, z2))
    print("Multiplication:", multiply_complex(z1, z2))
    print("Division:", divide_complex(z1, z2))
    print("Conjugate of z1:", conjugate_complex(z1))
    print("Modulus of z1:", modulus_complex(z1))
    print("Argument of z1:", argument_complex(z1))
    print("Polar form of z1:", polar_complex(z1))
    r, phi = polar_complex(z1)
    print("Rectangular form from polar (r, phi):", rect_complex(r, phi))
    print("z1 raised to power 2:", power_complex(z1, 2))
    print("Square root of z1:", sqrt_complex(z1))
    print("Exponential of z1:", exp_complex(z1))
    print("Natural logarithm of z1:", log_complex(z1))
    print("Are z1 and z2 approximately equal?", is_equal_complex(z1, z2))

def main():
    complex_operations()

if __name__ == "__main__":
    main()

def complex_operations():
    z1 = complex(3, 4)  # 3 + 4j
    z2 = complex(1, -2) # 1 - 2j

    print("z1:", z1)
    print("z2:", z2)
    print("Addition:", add_complex(z1, z2))
    print("Subtraction:", subtract_complex(z1, z2))
    print("Multiplication:", multiply_complex(z1, z2))
    print("Division:", divide_complex(z1, z2))
    print("Conjugate of z1:", conjugate_complex(z1))
    print("Modulus of z1:", modulus_complex(z1))
    print("Argument of z1:", argument_complex(z1))
    print("Polar form of z1:", polar_complex(z1))
    r, phi = polar_complex(z1)
    print("Rectangular form from polar (r, phi):", rect_complex(r, phi))
    print("z1 raised to power 2:", power_complex(z1, 2))
    print("Square root of z1:", sqrt_complex(z1))
    print("Exponential of z1:", exp_complex(z1))
    print("Natural logarithm of z1:", log_complex(z1))
    print("Are z1 and z2 approximately equal?", is_equal_complex(z1, z2))

def main():
    complex_operations()

    if __name__ == "__main__":
        main()
    
