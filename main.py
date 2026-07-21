import math
import numpy as np
import matplotlib.pyplot as plt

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

# visualisation
def plot_qubit_state(theta, phi):
    cartesian_coords = get_cartesian_coordinates(theta, phi)
    # x = c_c[0], y = c_c[1], z = c_c[2]

    # create a 3d figure/object
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')

    # create the vector
    # arguments: (starting x, starting y, starting z, direction x, direction y, direction z)
    ax.quiver(0,0,0,cartesian_coords[0], cartesian_coords[1], cartesian_coords[2])

    # set the bounds and plot limits of the shape
    ax.set_xlim([-1, 1])
    ax.set_ylim([-1,1])
    ax.set_zlim([-1, 1])
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    ax.set_title(f"Qubit State (θ={theta}°, φ={phi}°)")

    # to generate our 3d shape reference we need to build a wireframe but we need coordinates for that wireframe
    # so we can just generate coords from north to south and around the equator to build a shape from using np.linspace(start, stop, num) which generates num number of evenly spaced coords
    # from start to stop

    latitudes = np.linspace(0, math.pi, 50)
    longitudes = np.linspace(0, 2 * math.pi, 50)

    # create a 2d grid surface to connect them
    u, v = np.meshgrid(latitudes, longitudes)

    # u and v are our angle matrics but we need them in cartesian form using the same formula
    x = np.sin(u) * np.cos(v)
    y = np.sin(u) * np.sin(v)
    z = np.cos(u)

    ax.plot_wireframe(x, y, z, color='gray', alpha=0.2)

    plt.show()

plot_qubit_state(0, 0)