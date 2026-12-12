
import numpy as np
from constants import *


class Celestial_Body:
    def __init__(self, mass, name, radius):
        self.mass = mass
        self.name = name
        self.radius = radius
    
    def __str__(self):
        components = [
            "Celestial Body",
            f"Name: {self.name}",
            f"Mass: {self.mass}",
            f"Radius: {self.radius}"
        ]
        return '\n'.join(components)


class Sun(Celestial_Body):
    pass
#     def __init__(self, name, position, radius):
#         super().__init__(name, position, radius)


class Planet(Celestial_Body):
    pass


class Moon(Celestial_Body):
    pass


class System:
    def __init__(self, bodies, name, initial_positions, initial_velocities):
        # Core fields
        self.bodies = bodies
        self.name = name
        self.initial_positions = initial_positions
        self.initial_velocities = initial_velocities

        # More info
        self.N = len(bodies)
        self.masses = np.array([body.mass for body in bodies])
        self.body_names = [body.name for body in bodies]

        # Natural units of the system
        self.mass_unit = np.max(self.masses)
        self.length_unit = np.max(np.linalg.norm(initial_positions, axis=1))
        self.speed_unit = np.max(np.linalg.norm(initial_velocities, axis=1))
        self.time_unit = self.length_unit/self.speed_unit
        
        # Normalized quantities
        self.G_norm = G*self.mass_unit/self.length_unit/self.speed_unit**2
        self.masses_norm = self.masses/self.mass_unit
        self.initial_positions_norm = initial_positions/self.length_unit
        self.initial_velocities_norm = initial_velocities/self.speed_unit

    # def __repr__(self):
        # return f"System('{self.bodies}', '{self.name}', '{self.initial_positions}', '{self.initial_velocities}')"

    def __str__(self):
        components = [
            "System",
            f"Name: {self.name}",
            f"Bodies: {', '.join([body.name for body in self.bodies])}"
        ]
        return '\n'.join(components)

    # Functions to normalize or reconstitute units of different quantities
    # def normalize_mass(self, mass):
    #     return mass/self.mass_unit
    
    def normalize_length(self, length):
        return length/self.length_unit
    
    # def normalize_speed(self, speed):
    #     return speed/self.speed_unit
    
    def normalize_time(self, time):
        return time/self.time_unit
    
    # def reconstitute_mass(self, mass):
    #     return mass*self.mass_unit
    
    def reconstitute_length(self, length):
        return length*self.length_unit
    
    def reconstitute_speed(self, speed):
        return speed*self.speed_unit
    
    # def reconstitute_time(self, time):
    #     return time*self.time_unit
        
    