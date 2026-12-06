
from constants import *
from classes import *
from dynamics import *
from figures import *
from save_and_load import *



def main():

    system_name = "Solar System"
    system = load_system(system_name)

    times_specs = [0, year, day]
    times = np.arange(times_specs[0], times_specs[1], times_specs[2])
    times_specs.append(len(times))
    
    position_trajectories, velocity_trajectories = time_evolution(system, times)

    save_trajectories(system, times_specs, position_trajectories)
    position_trajectories = load_trajectories(system, times_specs)
    
    fig_position_trajectories(times, position_trajectories)
    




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