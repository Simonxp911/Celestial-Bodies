
import numpy as np
from constants import *
from classes import *

sun = Sun(M_sol, "Sun", 6.957e9)
earth = Planet(5.972e24, "Earth", 6.371e6)

sun_initial_position = np.array([0, 0, 0])
sun_initial_velocity = np.array([0, 0, 0])
earth_initial_position = np.array([au, 0, 0])
earth_initial_velocity = np.array([0, 2.978e4, 0])

bodies = [sun, earth]
initial_positions = np.array([sun_initial_position, earth_initial_position])
initial_velocities = np.array([sun_initial_velocity, earth_initial_velocity])

system = System(bodies, "Solar System (simple)", initial_positions, initial_velocities)