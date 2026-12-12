
from constants import *
from classes import *
from dynamics import *
from figures import *
from save_and_load import *



def main():

    system_name = "Solar System"
    times_specs = [0, 10*year, 3650]

    position_trajectories = calc_trajectories(system_name, times_specs)
    fig_position_trajectories(position_trajectories)
    
    
def calc_trajectories(system_name, times_specs):
    system = load_system(system_name)
    
    if check_trajectories_exist(system, times_specs):
        position_trajectories = load_trajectories(system, times_specs)
    else:
        position_trajectories, _ = time_evolution(system, times_specs)
        save_trajectories(system, times_specs, position_trajectories)
    
    return position_trajectories



if __name__ == "__main__":
    print("\n--- Running main() ---\n")
    main()



# TODO:
# Consider making the dynamics more object-oriented
#   -Let each body carry its own position, velocity and possibly force
#   -The dynamics would then update the objects as its calculated
#       -But this makes more sense if we were live calculating and plotting, rather than preparing a pre-calculated trajectory
#       -Maybe both can be implemented? If live calcuation is fast enough it would be cool to be able to affect the system as it evolves

# Make a function to calculate the total mechanical energy of the system to check if it's bound or not

# Make plotting in a separate window work
#   -That is, have a permanent interactive window open while still allowing the code to keep running

# Add fields to Sun, Planet, Moon to specify their appearance in Blender

# Make a function that increases radius of bodies in a nonlinear way, favoring smaller radii
#   -That is, the mapping should be monotonous such that larger bodies remain larger
#    but smaller radii should be increased more, such that the differences become smaller 
#   -Consider a function which on the interval [0, 1] is monotonous, above the line y=x, below y=1, for example any root or simply a(x-1) + 1 with a<1 