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
    return cmath.isclose(z1, z2, rel_tol=tol, abs_tol=tol)def conjugate_complex(z: complex) -> complex:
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