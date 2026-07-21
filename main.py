import math
import numpy as np

# a 2d state vector [1, 0]
# The Bloch Sphere maps every single-qubit state onto the surface of a 3d unit sphere with radius 1

# the north pole z = 1, pure state of 0 (Heads)
# the south pole z = -1, pure state of 1 (Tails)
# the equator z = 0, all 50/50 superpositions

# applying a quantum gate like the hadamard gate takes the state vector arrow starting at (0,0,0)
# and rotates it to a new location on the surface of the sphere

# point on a 3d sphere is theta (controls the tilt from top to bottom ranging from north pole to pi radians to south pole)
# and phi which controls the rotation around the equator ranging from 0 to 2pi radians

# on a 3d graph we need cartesian coordinates x, y, z. to convert from spherical to cartesian:
# x = sin(theta)cos(phi), y = sin(theta)sin(phi), z = cos(theta)

# angle converter
def get_cartesian_coordinates(theta, phi):
    converter = math.pi / 180

    theta = theta * converter
    phi = phi * converter

    x = np.sin(theta) * np.cos(phi)
    y = np.sin(theta) * np.sin(phi)
    z = np.cos(theta)

    return (x,y,z)
