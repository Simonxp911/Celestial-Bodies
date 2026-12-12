
import os
import numpy as np

system_dir = "C:\\Users\\simon\\Kodeprojekter\\Celestial bodies\\src\\systems\\"
trajec_dir = "C:\\Users\\simon\\Kodeprojekter\\Celestial bodies\\trajectories\\"



###
# Load a system from system_name.py
### 
def load_system(system_name):
    filename = system_dir + system_name + ".py"
    loc = {}
    exec(open(filename).read(), None, loc)
    return loc['system']


###
# Save trajectories (position, velocity, ...)
### 
def save_trajectories(system, times_specs, trajectories):
    # Make folder if it doesn't exist
    foldername = trajec_dir + system.name + f"_tspecs_{times_specs}" + "\\"
    if not os.path.exists(foldername):
        os.makedirs(foldername)

    # Save
    for i, body in enumerate(system.bodies):
        np.savetxt(foldername + body.name, trajectories[:, i, :])


###
# Load trajectories (position, velocity, ...)
### 
def load_trajectories(system, times_specs):
    foldername = trajec_dir + system.name + f"_tspecs_{times_specs}" + "\\"
    trajectories = np.zeros((times_specs[2], system.N, 3))
    for i, body in enumerate(system.bodies):
        trajectories[:, i, :] = np.loadtxt(foldername + body.name)
    return trajectories


###
# Check if trajectories already exist 
### 
def check_trajectories_exist(system, times_specs):
    foldername = trajec_dir + system.name + f"_tspecs_{times_specs}" + "\\"
    return os.path.exists(foldername)