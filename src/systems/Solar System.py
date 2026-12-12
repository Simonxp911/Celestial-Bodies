
import numpy as np
from constants import *
from classes import *

sun = Sun(M_sol, "Sun", 6.957e9)
mercury = Planet(0.33e24 , "Mercury",  2.439e6)
venus   = Planet(4.87e24 , "Venus"  ,  6.052e6)
earth   = Planet(5.97e24 , "Earth"  ,  6.378e6)
mars    = Planet(0.642e24, "Mars"   ,  3.396e6)
jupiter = Planet(1898e24 , "Jupiter", 71.492e6)
saturn  = Planet(568e24  , "Saturn" , 60.268e6)
uranus  = Planet(86.8e24 , "Uranus" , 25.559e6)
neptune = Planet(102e24  , "Neptune", 24.764e6)

# Positions and velocities on the date of 12.12.2026
sun_initial_position     = np.array([-1.225e5, -7.386e5, 1.278e4])*km
sun_initial_velocity     = np.array([9.916e-3, 5.460e-3, -2.162e-4])*km/second
mercury_initial_position = np.array([-4.93e7, -4.577e7, 8.429e5])*km
mercury_initial_velocity = np.array([2.297e1, -3.372e1, -4.863])*km/second
venus_initial_position   = np.array([-3.512e7, 1.009e8, 3.429e6])*km
venus_initial_velocity   = np.array([-3.322e1, -1.159e1, 1.758])*km/second
earth_initial_position   = np.array([2.651e7, 1.441e8, 3.792e3])*km
earth_initial_velocity   = np.array([-2.978e1, 5.274, -1.294e-3])*km/second
mars_initial_position    = np.array([-1.203e8, 2.118e8, 7.413e6])*km
mars_initial_velocity    = np.array([-2.017e1, -9.857, 2.878e-1])*km/second
jupiter_initial_position = np.array([-5.817e8, 5.445e8, 1.076e7])*km
jupiter_initial_velocity = np.array([-9.086, -8.927, 2.403e-1])*km/second
saturn_initial_position  = np.array([1.369e9, 3.222e8, -6.012e7])*km
saturn_initial_velocity  = np.array([-2.742, 9.383, -5.445e-2])*km/second
uranus_initial_position  = np.array([1.298e9, 2.6e9, -7.157e6])*km
uranus_initial_velocity  = np.array([-6.143, 2.724, 8.966e-2])*km/second
neptune_initial_position = np.array([4.462e9, 2.397e8, -1.078e8])*km
neptune_initial_velocity = np.array([-3.265e-1, 5.46, -1.053e-1])*km/second

bodies = [sun, mercury, venus, earth, mars, jupiter, saturn, uranus, neptune]
initial_positions  = np.array([sun_initial_position, mercury_initial_position, venus_initial_position, earth_initial_position, mars_initial_position, jupiter_initial_position, saturn_initial_position, uranus_initial_position, neptune_initial_position])
initial_velocities = np.array([sun_initial_velocity, mercury_initial_velocity, venus_initial_velocity, earth_initial_velocity, mars_initial_velocity, jupiter_initial_velocity, saturn_initial_velocity, uranus_initial_velocity, neptune_initial_velocity])

system = System(bodies, "Solar System", initial_positions, initial_velocities)