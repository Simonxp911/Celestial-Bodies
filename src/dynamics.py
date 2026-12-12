
import numpy as np
from scipy.integrate import odeint
from constants import *


###
# Perform time evolution of a system given a list of times 
### 
def time_evolution(system, times_specs):
    # Set up the times
    times = np.arange(times_specs[0], times_specs[1], (times_specs[1] - times_specs[0])/times_specs[2])
    
    # Normalize times (using the system's natural units) and gather the initial conditions
    times_norm = system.normalize_time(times)
    y0 = y_from_pos_and_vel(system.initial_positions_norm, system.initial_velocities_norm)

    # Evolve
    ys = odeint(equation_of_motion, y0, times_norm, args=(system.G_norm, system.masses_norm))

    # Extract result and return
    pos_and_vels_norm = [pos_and_vel_from_y(y, system.N) for y in ys]
    position_trajectories_norm = np.array([pos_and_vel[0] for pos_and_vel in pos_and_vels_norm])
    velocity_trajectories_norm = np.array([pos_and_vel[1] for pos_and_vel in pos_and_vels_norm])
    return system.reconstitute_length(position_trajectories_norm), system.reconstitute_speed(velocity_trajectories_norm)


###
# The equation of motion of celestial bodies interacting with gravity
### 
def equation_of_motion(y, t, G_norm, masses):
    # Extract variables
    N = len(masses)
    positions, velocities = pos_and_vel_from_y(y, N)

    # Calculate pair-wise forces
    forces = np.zeros((N, 3))
    for i in range(N-1):
        for j in range(i+1, N):
            force = gravitatational_force(G_norm, masses[i], masses[j], positions[i, :], positions[j, :])
            forces[i, :] += force
            forces[j, :] -= force

    # Calculate, gather, and return the derivatives
    dxdt = velocities
    dvdt = forces/masses[:, np.newaxis]
    return y_from_pos_and_vel(dxdt, dvdt)
    

###
# Newtonian gravitational force
### 
def gravitatational_force(grav_const, mass1, mass2, position1, position2):
    rvec = position2 - position1
    r = np.linalg.norm(rvec)
    return grav_const*mass1*mass2*rvec/r**3


###
# Utility function to extract the y-vector from positions and velocities to facilitate odeint()
### 
def y_from_pos_and_vel(positions, velocities):
    return np.concatenate((positions.flatten(), velocities.flatten()))


###
# Utility function to extract positions and velocities from the y-vector which is the output of odeint()
### 
def pos_and_vel_from_y(y, N):
    return np.reshape(y[:3*N], (N, 3)), np.reshape(y[3*N:], (N, 3))