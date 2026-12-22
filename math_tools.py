import math


def trigo(angle_deg):
    """Renvoie (cos, sin, tan) pour un angle en degrés."""
    rad = math.radians(angle_deg)      # math.cos/sin/tan attendent des radians
    c = math.cos(rad)
    s = math.sin(rad)
    # tan n'existe pas quand cos = 0 (90°, 270°...)
    t = None if abs(c) < 1e-12 else s / c
    return c, s, ts